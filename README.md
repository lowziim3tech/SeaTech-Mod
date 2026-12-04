# SeaTech Mod

Bộ tiện ích Minecraft của SeaTech: hỗ trợ xây farm, đặt block theo schematic, quản lý Crafter và treo AFK.

**Minecraft 1.21.11 · Fabric**

Easyplace và SeaTechCrafter dùng cùng Meteor Client. AutoSellAxe chạy độc lập trên Fabric và yêu cầu Fabric API.

[Tham gia Discord SeaTech](https://discord.gg/seatechh) để nhận mod, schematic miễn phí và hỗ trợ sử dụng.

## Tải xuống

| Mod | Phiên bản | Công dụng | Download |
| --- | --- | --- | --- |
| **SeaTech Easyplace** | **1.0.6** | Hỗ trợ đặt block theo schematic, căn hướng và Main Menu SeaTech. | **[Tải file .jar](https://github.com/lowziim3tech/SeaTech-Mod/raw/refs/heads/main/mods/SeaTech-Easyplace-1.21.11-1.0.6.jar)** |
| **SeaTechCrafter** | **1.0.0** | Thiết lập mẫu ô chế tạo, kiểm tra và dọn dàn Crafter. | **[Tải file .jar](https://github.com/lowziim3tech/SeaTech-Mod/raw/refs/heads/main/mods/SeaTechCrafter-1.21.11-1.0.0.jar)** |
| **AutoSellAxe** | **1.1.2** | Main Menu SeaTech, giữ chuột trái + phải, reconnect và webhook Discord. | **[Tải file .jar](https://github.com/lowziim3tech/SeaTech-Mod/raw/refs/heads/main/mods/AutoSellAxe-1.1.2.jar)** |

## SeaTech Easyplace

Hỗ trợ chọn vật liệu và căn hướng block theo schematic khi xây farm.

Bản **1.0.6** đồng bộ tên tác giả addon thành **SeaTech** và chuyển namespace lõi xoay sang `dev.seatech.easyplace.rotation`. Logic đặt block và mã định danh cấu hình được giữ nguyên. Thông tin tác giả và giấy phép của các thành phần tích hợp nằm trong `META-INF/licenses/` của file JAR.

- **Đặt theo schematic:** tìm góc đặt phù hợp với hướng block trong bản thiết kế.
- **Chọn vật liệu:** tự chọn vật liệu trên hotbar hoặc lấy từ túi đồ khi bật tùy chọn tương ứng.
- **Kiểm tra hướng:** chặn lượt đặt khi không tìm được góc phù hợp nếu bật `block-wrong-facing`.
- **Hướng thủ công:** chọn Auto, Up, Down, Front, Back, Left hoặc Right.
- **Đặt không cần sneak:** hỗ trợ đặt block lên các khối có giao diện.
- **Tùy chỉnh Easy Place:** thời gian chờ lấy vật liệu, biên góc và thông báo trong game.
- **Easyplace V2:** dùng cách đặt block từ SeaTech Farm 2.3.6. Trong **Items**, chọn **Return Hotbar Slot** (1–9) để **Auto Swap Back** quay về ô đó sau khi đặt block theo schematic. Mặc định là ô 1.

### Main Menu SeaTech

Giao diện giấy vẽ tay với thương hiệu SeaTech và đường dẫn **discord.gg/seatechh**.

Các nút Singleplayer, Multiplayer, Options và Quit Game giữ chức năng tương ứng. Nút **Discord** mở cộng đồng SeaTech khi bấm. Bố cục tự căn theo kích thước cửa sổ và GUI Scale.

### Bật chế độ Auto

Trong Meteor, mở nhóm **SeaTech Easyplace** và bật **Easy Place** hoặc **Easyplace V2**. Bật **Rotation Spoofer**, **Litematica Smart Placement**, rồi chọn **Direction: Auto**.

Nạp và căn vị trí schematic bằng Litematica trước khi đặt block. Nếu Easy Place báo không tìm được hướng phù hợp, hãy thử bấm một mặt khác của khối.

## SeaTechCrafter

Bộ công cụ hỗ trợ thiết lập và kiểm tra dàn Crafter.

| Module | Chức năng |
| --- | --- |
| **Crafter Setup** | Chọn mẫu bật/tắt cho 9 ô, sau đó mở từng Crafter để áp dụng cấu hình. |
| **Crafter Output ESP** | Đánh dấu và vẽ đường tới những Crafter chưa xuất vật phẩm kể từ khi bật module. |
| **Crafter Cleaner** | Giữ vật phẩm trong whitelist; tự lấy vào túi hoặc vứt vật phẩm ngoài danh sách khỏi Crafter đang mở. |
| **GUI Close** | Tự đóng giao diện Crafter, rương, hopper và các giao diện được chọn sau thời gian tùy chỉnh. |

## AutoSellAxe

Tiện ích treo AFK phía client, hỗ trợ giữ chuột, kết nối lại server và theo dõi qua Discord.

### Giao diện Main Menu SeaTech

Từ **1.1.2**, AutoSellAxe có nền giấy vẽ tay và bố cục menu giống **SeaTech Easyplace**. Các nút **Singleplayer**, **Multiplayer**, **Options**, **Quit Game** và **Discord** hoạt động theo chức năng tương ứng; vị trí nút tự căn theo kích thước cửa sổ và GUI Scale.

Giao diện chạy độc lập trên Fabric, không yêu cầu Meteor Client. Khi cài cùng SeaTech Easyplace, AutoSellAxe nhường phần menu cho Easyplace để tránh áp dụng hai lần.


### Tính năng

- **Giữ chuột trái + phải:** bật/tắt bằng một phím.
- **Auto reconnect:** tự kết nối lại server sau khi mất kết nối; chỉnh thời gian chờ bằng lệnh.
- **Đếm ngược reconnect:** hiển thị thời gian chờ trên màn hình mất kết nối.
- **Discord webhook:** gửi thông báo mất kết nối, kết nối lại và dừng do thông báo server; có tùy chọn báo khi người chơi lại gần.
- **Dừng khi server cập nhật:** bản 1.1.2 tự thoát và dừng reconnect khi phát hiện thông báo khớp danh sách `stopPhrases`.

### Phím tắt mặc định

| Phím | Chức năng |
| --- | --- |
| **F8** | Bật/tắt giữ chuột trái + phải. |
| **F9** | Bật/tắt auto reconnect. |

Đổi phím tại **Options → Controls → Key Binds → AutoSellAxe**.

### Lệnh trong game

| Lệnh | Chức năng |
| --- | --- |
| `/autoreconnect` | Xem trạng thái auto reconnect và thời gian chờ. |
| `/autoreconnect on` | Bật auto reconnect. |
| `/autoreconnect off` | Tắt auto reconnect. |
| `/autoreconnect set <seconds>` | Đặt thời gian chờ reconnect theo giây. Ví dụ: `/autoreconnect set 5`. |
| `/webhook` | Xem trạng thái cấu hình webhook. |
| `/webhook set <url>` | Lưu URL Discord webhook và gửi tin nhắn thử. |
| `/webhook test` | Gửi tin nhắn thử đến webhook đã cấu hình. |
| `/webhook clear` | Xóa webhook đã lưu. |
| `/webhook player on` | Bật thông báo khi người chơi lại gần. |
| `/webhook player off` | Tắt thông báo khi người chơi lại gần. |

URL webhook dùng dạng `https://discord.com/api/webhooks/...`.

### Cấu hình dừng tự động

File cấu hình nằm tại `config/afkhelper.json` trong thư mục game. Danh sách `stopPhrases` mặc định của **1.1.2** gồm:

- `Servers are updating, do not teleport`
- `Your server is restarting`
- `You are waiting in proxy limbo`
- `Connected to proxy limbo`

Khi gặp một trong các thông báo này, mod tự thoát server và dừng reconnect. Đây là hành vi có sẵn trong file **1.1.2** được cung cấp ở repo.

## Cài đặt

### Yêu cầu theo từng mod

| Mod | Minecraft | Môi trường và thư viện |
| --- | --- | --- |
| **SeaTech Easyplace 1.0.6** | **1.21.11** | Java 21+, Fabric Loader 0.19.5+, Meteor Client; dùng Litematica và MaLiLib cho schematic. |
| **SeaTechCrafter 1.0.0** | **1.21.11** | Java 21+, Fabric Loader và Meteor Client tương thích. |
| **AutoSellAxe 1.1.2** | **1.21.11** | Java 21+, Fabric Loader 0.17.0+ và Fabric API tương thích. Không yêu cầu Meteor Client. |

### Các bước cài

1. Cài Fabric và các thư viện tương ứng với mod cần dùng trong bảng trên.
2. Tải file `.jar` từ mục **Tải xuống**, rồi đặt vào thư mục `mods` của bản Minecraft đang chạy. Với launcher mặc định, đường dẫn là `.minecraft/mods`.
3. Khi cập nhật, xóa file phiên bản cũ của cùng mod trước khi thêm bản mới.
4. Khởi động Minecraft bằng Fabric.
5. Với **Easyplace / SeaTechCrafter**, mở giao diện Meteor để bật và cấu hình module. Với **AutoSellAxe**, vào server rồi dùng **F8**, **F9** hoặc các lệnh ở trên.

Chỉ bật một công cụ tự động đặt block tại một thời điểm. Các mod thay Main Menu khác có thể ảnh hưởng đến giao diện SeaTech.

Có thể đối chiếu mã SHA-256 của các file tải xuống trong [SHA256SUMS.txt](SHA256SUMS.txt).

## Cộng đồng

**[discord.gg/seatechh](https://discord.gg/seatechh)**

Nhận mod, schematic, thông báo cập nhật và hỗ trợ từ cộng đồng SeaTech.
