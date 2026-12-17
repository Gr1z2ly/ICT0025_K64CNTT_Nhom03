# KỊCH BẢN TRÌNH BÀY — FreshMart (Web app siêu thị mini)

> Dùng cho video quay màn hình + giọng nói. Mỗi thành viên tự quay phần mình.
> Khi nói phần nào, mở màn hình đúng như ghi ở cột "Màn hình cần mở".
> Giữ tốc độ nói chậm, rõ ràng. Tổng thời lượng gợi ý: 8–12 phút.

---

## 0. Mở đầu chung (Coordinator — Bun Hin Thăm Ma Vị Chai)

**Màn hình cần mở:** Trang chủ `index.php` (đang chạy trên XAMPP).

**Lời nói:**
"Xin chào thầy/cô và các bạn. Nhóm chúng em xin trình bày đồ án Lập trình Web với đề tài FreshMart — Web app siêu thị mini, viết bằng PHP và MySQL, chạy trên XAMPP. Em là Bun Hin Thăm Ma Vị Chai, vai trò Coordinator, đại diện nhóm giới thiệu tổng quan.

FreshMart mô phỏng siêu thị mini theo phong cách WinMart. Hệ thống có 4 danh mục sản phẩm, giỏ hàng AJAX không tải lại trang, mã giảm giá, đặt hàng, theo dõi đơn hàng, đăng ký/đăng nhập thành viên, và trang quản trị cho admin.

Mở đầu em xin mời các thành viên trình bày phần mình."

---

## 1. Bun Hin Thăm Ma Vị Chai — Coordinator (DB, Auth, Basket, Admin, CSV)

### 1.1 Cơ sở dữ liệu

**Màn hình cần mở:** phpMyAdmin → database `freshmart` → danh sách 6 bảng; sau đó mở file `database.sql` trong editor.

**Lời nói:**
"Phần đầu tiên em trình bày là thiết kế cơ sở dữ liệu. Nhóm thiết kế 6 bảng: `taikhoan`, `danhmuc`, `sanpham`, `vouchers`, `donhang`, `chitietdonhang`. Khóa chính dùng `INT UNSIGNED AUTO_INCREMENT`. Khóa ngoại có quy tắc xóa: danh mục không xóa được khi còn sản phẩm (RESTRICT), đơn hàng xóa thì chi tiết xóa theo (CASCADE), sản phẩm đã có trong đơn không xóa được (RESTRICT). Tiền tệ dùng `DECIMAL(12,0)` để tránh sai số làm tròn. Múi giờ đặt `+07:00`, mã hóa `utf8mb4`."

### 1.2 Đăng nhập / Đăng ký / Phân quyền

**Màn hình cần mở:** `login.php` → đăng nhập admin `0909999999`/`password123` → chuyển sang `index.php` với tên admin hiển thị.

**Lời nói:**
"Tiếp theo là đăng nhập và phân quyền. Mật khẩu lưu bằng `password_hash` và kiểm tra bằng `password_verify`. Sau khi đăng nhập, `session_regenerate_id(true)` để tránh session fixation. Phân quyền kiểm tra ở máy chủ bằng `require_login()` và `require_admin()` trong `includes/auth.php`. Nếu khách gọi thẳng URL quản trị, hệ thống chặn và chuyển về trang chủ."

**Màn hình cần mở:** Gõ trực tiếp `admin_products.php` khi chưa đăng nhập → thấy thông báo lỗi / chuyển trang.

### 1.3 Giỏ hàng, Voucher, Đặt hàng

**Màn hình cần mở:** `index.php` → thêm sản phẩm vào giỏ → mở giỏ hàng trượt → `basket.php` → chọn voucher → đặt hàng → `orders.php`.

**Lời nói:**
"Giỏ hàng lưu trong session, cập nhật bằng AJAX qua `api/basket.php`, kiểm tra CSRF token. Voucher có 3 loại: giảm tiền cố định, miễn phí giao hàng, giảm phần trăm theo danh mục. Khi đặt hàng, hệ thống mở transaction: sinh mã đơn, ghi `donhang`, ghi `chitietdonhang`, trừ tồn kho bằng `GREATEST(0, stock_qty - ?)`, cộng điểm thành viên (1 điểm / 1.000₫). Nếu có lỗi thì rollback. Khách chưa đăng nhập vẫn đặt được, `user_id` để rỗng."

### 1.4 Quản trị sản phẩm và CSV

**Màn hình cần mở:** `admin_products.php` → thêm sản phẩm → sửa → xóa → tìm kiếm/lọc → xuất CSV → tải CSV mẫu → nhập CSV (dùng tệp `A-du-lieu-dung.csv`).

**Lời nói:**
"Trang quản trị cho admin: thêm, sửa, xóa sản phẩm, tìm kiếm và lọc theo danh mục. Xóa sản phẩm đã có trong đơn sẽ bị chặn do khóa ngoại RESTRICT. Nhập/xuất CSV UTF-8 có BOM; khi nhập, hệ thống kiểm tra từng dòng và báo số dòng thành công/lỗi kèm lý do. Ví dụ tệp B có 2 dòng lỗi, 1 dòng thành công."

---

## 2. Bạc Thị Phương Hằng — Navigator (Kiểm chứng tài liệu & Bảo mật)

**Màn hình cần mở:** Mở `README.md`, `PHAN_CONG.md`, `DONG_GOP.md`, `PROGRESS.md` và `database.sql`.

**Lời nói:**
"Em là Bạc Thị Phương Hằng, vai trò Navigator. Nhiệm vụ của em là kiểm chứng thông tin với giáo trình mục 1.1–1.12 và rà bảo mật.

Về thiết kế bảng: em kiểm tra khóa chính, khóa ngoại, ràng buộc và kiểu dữ liệu trong `database.sql` khớp với yêu cầu môn học. Về bảo mật: mọi câu SQL có dữ liệu người dùng đều dùng prepared statements với tham số `?`, mọi biến in ra đều qua hàm `h()` (htmlspecialchars), mọi form thay đổi dữ liệu đều có CSRF token. Mật khẩu băm bằng `password_hash`. Session cookie đặt HttpOnly, SameSite=Lax, bật Secure khi HTTPS.

Em cũng kiểm tra báo cáo và tài liệu trước khi chốt: `README.md` mô tả đúng tên CSDL, 6 bảng, cách cài đặt và tài khoản mẫu. `PHAN_CONG.md` và `DONG_GOP.md` ghi rõ phân công và đóng góp từng thành viên."

---

## 3. Hạ Minh Khánh — Driver (Giao diện & Trải nghiệm)

**Màn hình cần mở:** `index.php` (trang chủ) → `catalog.php` (danh mục, tìm kiếm, lọc) → giỏ hàng trượt → `basket.php` → `orders.php` (trạng thái đơn) → `admin_products.php`.

**Lời nói:**
"Em là Hạ Minh Khánh, vai trò Driver. Em chịu trách nhiệm giao diện và trải nghiệm người dùng.

Trang chủ có hero banner, strip voucher và lưới sản phẩm nổi bật. Danh mục có sidebar lọc theo danh mục, tìm kiếm theo tên/hãng, sắp xếp theo giá. Thẻ sản phẩm dùng chung trong `includes/product_card.php`, nút thêm vào giỏ và stepper số lượng đồng bộ qua AJAX.

Giỏ hàng có bảng tóm tắt, voucher selector, form checkout. Header 2 tầng responsive, ô nhập cao tối thiểu 44px để bấm dễ trên điện thoại. Footer 2 cột. Bảng quản trị hiển thị dạng thẻ trên điện thoại, dạng bảng trên máy tính. Em ghi lại toàn bộ tiến độ vào `PROGRESS.md` sau mỗi buổi làm."

---

## 4. PAOTHOR_THAN_SA_MAY — Tester (Kiểm thử & Ảnh minh chứng)

**Màn hình cần mở:** `TESTING.md`, thư mục `docs/screenshots/`, và chạy thử trên trình duyệt (thêm/sửa/xóa sản phẩm, đăng ký, đặt hàng, nhập CSV, phân quyền).

**Lời nói:**
"Em là PAOTHOR_THAN_SA_MAY, vai trò Tester. Em chạy thử toàn bộ chức năng và chụp ảnh minh chứng.

Em kiểm thử: thêm/xem/sửa/xóa/tìm kiếm sản phẩm; đăng nhập, đăng xuất, đăng ký; AJAX giỏ hàng cả trường hợp thành công và lỗi; nhập/xuất CSV với các tệp đúng, sai định dạng, trùng slug, file rỗng, thiếu cột; phân quyền bằng cách gọi thẳng URL quản trị khi không có quyền. Kết quả ghi trong `TESTING.md` (72 mục). Ảnh minh chứng lưu trong `docs/screenshots/`. Em cũng chạy thử responsive ở khổ 360–1366px, không trang nào tràn ngang."

---

## 5. Kết thúc chung (Coordinator)

**Màn hình cần mở:** Trang chủ `index.php` hoặc sơ đồ ERD trong `docs/ERD.md`.

**Lời nói:**
"Tóm lại, FreshMart đã hoàn thành các chức năng chính theo Checklist môn học: thiết kế CSDL, kết nối DB, đăng nhập/phân quyền, giỏ hàng AJAX, voucher, đặt hàng có transaction, quản trị sản phẩm, nhập/xuất CSV, giao diện responsive. Nhóm xin cảm ơn thầy/cô đã theo dõi. Nếu có câu hỏi, nhóm sẵn sàng trả lời."

---

## Gợi ý khi quay

- Mỗi người tự quay màn hình + giọng nói, thời lượng 2–3 phút/người.
- Mở đúng màn hình trước khi nói; đừng chuyển tab quá nhanh.
- Nếu thao tác trên trình duyệt, nói chậm để người xem theo kịp.
- Tên file video gợi ý: `01_Coordinator.mp4`, `02_Navigator.mp4`, `03_Driver.mp4`, `04_Tester.mp4`.
- Sau đó ghép 4 video theo thứ tự 1→4, thêm tiêu đề tên người và vai trò ở đầu mỗi phần.
