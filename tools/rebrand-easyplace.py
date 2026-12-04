#!/usr/bin/env python3
"""Package the SeaTech branding update without changing placement bytecode."""

from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import re
import struct
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "mods/SeaTech-Easyplace-1.21.11-1.0.5.jar"
DESTINATION = ROOT / "mods/SeaTech-Easyplace-1.21.11-1.0.6.jar"
REPLACEMENTS = (
    (b"dev/seatech/easyplace/mewcore", b"dev/seatech/easyplace/rotation"),
    (b"dev.seatech.easyplace.mewcore", b"dev.seatech.easyplace.rotation"),
)
RELEASE_NOTE = """SeaTech Easyplace 1.0.6 | Minecraft 1.21.11

The addon author and product metadata use SeaTech branding. The rotation
implementation now uses dev.seatech.easyplace.rotation throughout compiled
classes, reflective lookups, mixin configuration and embedded rebuild inputs.
Placement logic, settings identifiers and saved configuration paths are retained.
The original third-party author and license notices remain under META-INF/licenses.

Validation: constant-pool relocation with unchanged method/attribute bytes,
internal class reference and mixin resolution, unchanged upstream notices,
and JVM bytecode structure/data-flow verification. No live Minecraft test.

Previous release notes follow.

"""


def rename(value: bytes) -> bytes:
    for old, new in REPLACEMENTS:
        value = value.replace(old, new)
    return value


def renamed_path(name: str) -> str:
    return rename(name.encode()).decode()


def constant_pool(data: bytes) -> tuple[list[tuple[int, bytes]], int]:
    if data[:4] != b"\xca\xfe\xba\xbe":
        raise ValueError("Invalid class header")
    count = struct.unpack_from(">H", data, 8)[0]
    entries: list[tuple[int, bytes]] = []
    index, offset = 1, 10
    while index < count:
        start = offset
        tag = data[offset]
        offset += 1
        if tag == 1:
            length = struct.unpack_from(">H", data, offset)[0]
            offset += 2 + length
        elif tag in (3, 4, 9, 10, 11, 12, 17, 18):
            offset += 4
        elif tag in (5, 6):
            offset += 8
            index += 1
        elif tag in (7, 8, 16, 19, 20):
            offset += 2
        elif tag == 15:
            offset += 3
        else:
            raise ValueError(f"Unexpected constant-pool tag {tag}")
        entries.append((tag, data[start:offset]))
        index += 1
    return entries, offset


def rebrand_class(data: bytes) -> bytes:
    entries, end = constant_pool(data)
    parts = [data[:10]]
    for tag, raw in entries:
        if tag == 1:
            value = rename(raw[3:])
            raw = b"\x01" + struct.pack(">H", len(value)) + value
        parts.append(raw)
    parts.append(data[end:])
    result = b"".join(parts)
    # Constant-pool indices and all executable instructions stay identical.
    assert result[constant_pool(result)[1]:] == data[end:]
    return result


def transform_archive(data: bytes, *, release: bool = False) -> bytes:
    output = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as source:
        with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as dest:
            for entry in source.infolist():
                name, content = entry.filename, source.read(entry)
                if name.startswith("META-INF/licenses/"):
                    pass  # Preserve original authorship and license records verbatim.
                elif name.endswith(".class"):
                    content = rebrand_class(content)
                    name = renamed_path(name)
                elif name.endswith(".zip"):
                    content = transform_archive(content)
                else:
                    content = rename(content)
                    name = renamed_path(name)
                if release and name == "fabric.mod.json":
                    metadata = json.loads(content)
                    metadata["version"] = "1.0.6"
                    metadata["authors"] = ["SeaTech"]
                    # Upstream credits remain in the bundled, unmodified notices.
                    metadata.pop("contributors", None)
                    metadata.setdefault("custom", {})["seatech:third-party-notices"] = "META-INF/licenses/"
                    content = (json.dumps(metadata, ensure_ascii=False, indent=2) + "\n").encode()
                if release and name == "META-INF/seatech-easyplace/README.txt":
                    content = RELEASE_NOTE.encode() + content
                info = zipfile.ZipInfo(name, entry.date_time)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = entry.external_attr
                dest.writestr(info, content)
            if release:
                # Include this exact transformation for reproducible future updates.
                info = zipfile.ZipInfo("META-INF/seatech-easyplace/rebrand-easyplace.py", (2026, 12, 5, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                dest.writestr(info, Path(__file__).read_bytes())
    return output.getvalue()


def validate(original: bytes, updated: bytes) -> dict[str, int]:
    classes = notices = 0
    with zipfile.ZipFile(io.BytesIO(original)) as before, zipfile.ZipFile(io.BytesIO(updated)) as after:
        assert after.testzip() is None
        assert len(after.namelist()) == len(set(after.namelist()))
        for name in before.namelist():
            if name.startswith("META-INF/licenses/"):
                assert before.read(name) == after.read(name), name
                notices += 1
            if name.endswith(".class"):
                old, new = before.read(name), after.read(renamed_path(name))
                assert new == rebrand_class(old), name
                assert new[constant_pool(new)[1]:] == old[constant_pool(old)[1]:], name
                classes += 1
        available = set(after.namelist())
        for name in after.namelist():
            if name.endswith(".class"):
                for tag, raw in constant_pool(after.read(name))[0]:
                    if tag != 1:
                        continue
                    value = raw[3:]
                    assert b"mewcore" not in value, (name, value)
                    # Resolve both JVM references and reflective dotted class names.
                    for found in re.findall(rb"dev/seatech/easyplace/[A-Za-z0-9_/$]+", value):
                        assert found.decode() + ".class" in available, (name, found)
                    if value.startswith(b"dev.seatech.easyplace.rotation.") and not value.endswith(b"."):
                        assert value.decode().replace(".", "/") + ".class" in available, (name, value)
            if name.endswith(".mixins.json"):
                config = json.loads(after.read(name))
                prefix = config["package"].replace(".", "/") + "/"
                for category in ("client", "mixins", "server"):
                    for mixin in config.get(category, []):
                        assert prefix + mixin.replace(".", "/") + ".class" in available
        metadata = json.loads(after.read("fabric.mod.json"))
        assert metadata["version"] == "1.0.6"
        assert metadata["authors"] == ["SeaTech"]
        assert all(config in available for config in metadata["mixins"])
        assert not any("/mewcore/" in name for name in available)
    return {"classes_checked": classes, "original_notice_files_preserved": notices}


def main() -> None:
    original = SOURCE.read_bytes()
    assert hashlib.sha256(original).hexdigest() == "3d0aec7957da620262474c5f84fea92e462900b4f06fd22035e9339c2ad81bc9"
    updated = transform_archive(original, release=True)
    checks = validate(original, updated)
    DESTINATION.write_bytes(updated)
    print(json.dumps({"output": str(DESTINATION), "size": len(updated), "sha256": hashlib.sha256(updated).hexdigest(), **checks}))


if __name__ == "__main__":
    main()
