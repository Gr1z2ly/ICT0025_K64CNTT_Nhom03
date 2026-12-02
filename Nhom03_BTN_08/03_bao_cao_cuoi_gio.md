# Báo cáo cuối giờ — Sáng 02/12/2026 (BTN_08)

**Dự án nhóm:** AnAn Shop (Website bán quần áo PHP + MySQL)  
**Vai trò trình bày:** Presenter & Supporter *(điền tên thành viên trước khi báo cáo)*

---

## 1. Kết quả đã đạt được của nhóm tính tới thời điểm này

Nhóm đã hoàn thiện và chạy kiểm thử thành công phiên bản đầy đủ của website **AnAn Shop** trên môi trường **XAMPP (Apache + PHP 8.3 + MariaDB)**:

- **Trang cửa hàng (`index.php`):**
  - Hiển thị danh mục và sản phẩm kèm hình ảnh thực tế, số lượng tồn kho (`Còn X sp` / `Sắp hết` / `Hết hàng`).
  - Lọc theo danh mục, tìm kiếm và thêm vào giỏ hàng bằng **AJAX** mượt mà, không bị giật/tải lại trang.
  - Hỗ trợ chọn **Kích cỡ (Size)** và **Màu sắc (Màu)** kèm chấm màu trực quan ngay trên thẻ sản phẩm.
  - Có cả 2 nút **Thêm giỏ** và **Mua ngay** (chuyển thẳng sang trang thanh toán).
- **Trang chi tiết & Giỏ hàng (`pages/chitiet.php`, `pages/giohang.php`):**
  - Cho phép mua cùng một sản phẩm với nhiều Size/Màu khác nhau.
  - Hỗ trợ **đổi Size và đổi Màu trực tiếp trong giỏ hàng** trước khi đặt mua.
- **Đặt hàng & Tồn kho an toàn (`pages/dathang.php`, `pages/thanhcong.php`):**
  - Sử dụng Transaction + khóa dòng `SELECT ... FOR UPDATE` kiểm tra tồn kho trước khi trừ, chống bán vượt kho.
- **Theo dõi trạng thái đơn hàng phía người dùng (`pages/donhang.php`):**
  - Tự động hiển thị đơn hàng vừa đặt, hỗ trợ tra cứu theo số điện thoại hoặc mã đơn, có thanh tiến trình 3 bước (`Chờ xử lý` → `Đang giao hàng` → `Đã hoàn thành`).
- **Trang quản trị Admin (`admin/index.php`, `admin/sanpham.php`):**
  - Quản lý đơn hàng, cập nhật trạng thái và **tự động hoàn tồn kho** khi hủy đơn.
  - Thêm/sửa/xóa sản phẩm, cấu hình Size/Màu, điều chỉnh tồn kho nhanh (`-`, `+`, `+10`) bằng AJAX.
- **Giao diện, kiểm thử & đóng gói:**
  - Chuyển sang font **`Be Vietnam Pro`** hiển thị tiếng Việt sắc nét, đồng bộ bảng màu thương hiệu AnAn Shop.
  - Có hệ thống **sao lưu & khôi phục** dữ liệu tự động (`backup`/`restore`), hỗ trợ chia sẻ bản demo qua Cloudflare Tunnel, và đã đóng gói kho **GitHub sạch** (tách mật khẩu/cấu hình cá nhân, kèm file SQL tự tạo database và `README_VN.md`, `README_TH.md`, `LICENSE` MIT).

---

## 2. Kết quả thảo luận của buổi (Chủ đề: `INCLUDE` & `REQUIRE`)

- Nhóm đã hệ thống hóa sự khác biệt giữa 4 cấu trúc **`include`**, **`require`**, **`include_once`**, và **`require_once`** (về mức độ lỗi `E_WARNING` vs Fatal Error và khả năng chống nạp trùng).
- Đối chiếu trực tiếp vào mã nguồn **AnAn Shop**:
  - Xác nhận việc dùng `require_once __DIR__ . '/../config/database.php'` và `includes/cart.php` là đúng chuẩn để tránh lỗi thiếu kết nối CSDL và tránh khai báo trùng hàm.
  - Xác định các lưu ý an toàn: luôn dùng `__DIR__` cho đường dẫn và tuyệt đối không truyền trực tiếp `$_GET` vào `include`/`require` (phòng chống lỗi bảo mật LFI).
- Thống nhất kế hoạch refactor tiếp theo: gom các hàm tiện ích (`e()`, `money()`, icon) vào `includes/functions.php` (`require_once`) và tách `header.php`, `footer.php` (`include`) để giảm lặp mã giữa các trang.

---

## 3. Đề xuất hoặc yêu cầu (nếu có)

- **Về kỹ thuật dự án:** Ở giai đoạn tiếp theo, nhóm dự kiến bổ sung đăng nhập bảo vệ trang `/admin/`, tách `header.php`/`footer.php` dùng `include` và cân nhắc tách tồn kho riêng cho từng biến thể Size/Màu.
- **Yêu cầu góp ý từ giảng viên:** Nhờ thầy/cô góp ý thêm về cấu trúc thư mục (`pages/`, `includes/`, `admin/`, `config/`) và cách quản lý giỏ hàng theo biến thể Size/Màu của nhóm đã hợp lý cho môn học chưa.
