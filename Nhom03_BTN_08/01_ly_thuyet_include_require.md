# Thảo luận BTN_08: `INCLUDE` và `REQUIRE` trong PHP

**Ngày thực hiện:** 02/12/2026  
**Dự án nhóm:** AnAn Shop (Website bán quần áo PHP + MySQL)

---

## 1. Khái niệm chung

Trong PHP, `include` và `require` là hai cấu trúc ngôn ngữ (language constructs) dùng để **nhúng (nạp) nội dung của một tệp PHP khác** vào tệp hiện tại tại thời điểm thực thi.

**Lợi ích chính:**
- **Tái sử dụng mã nguồn (DRY — Don't Repeat Yourself):** Viết một lần các phần dùng chung như kết nối CSDL (`database.php`), hàm tiện ích (`functions.php`), thanh điều hướng (`header.php`), chân trang (`footer.php`) rồi gọi lại ở nhiều trang.
- **Dễ bảo trì:** Khi cần sửa cấu hình CSDL hoặc đổi menu/logo, chỉ cần sửa 1 tệp duy nhất thay vì sửa hàng chục tệp.
- **Tổ chức dự án rõ ràng:** Tách biệt cấu hình (`config/`), thư viện dùng chung (`includes/`), giao diện người dùng (`pages/`), và quản trị (`admin/`).

---

## 2. Phân biệt `include`, `require`, `include_once`, `require_once`

| Tiêu chí | `include` | `require` | `include_once` | `require_once` |
| :--- | :--- | :--- | :--- | :--- |
| **Khi không tìm thấy tệp** | Phát sinh cảnh báo (`E_WARNING`), chương trình **vẫn tiếp tục chạy** | Phát sinh lỗi nghiêm trọng (`E_COMPILE_ERROR` / Fatal Error), chương trình **dừng ngay lập tức** | Giống `include` (`E_WARNING`, tiếp tục chạy) | Giống `require` (Fatal Error, dừng ngay) |
| **Gọi trùng nhiều lần** | Nạp lại tệp mỗi lần gọi (có thể gây lỗi *Cannot redeclare function*) | Nạp lại tệp mỗi lần gọi | PHP kiểm tra nếu tệp **đã được nạp rồi thì bỏ qua** | PHP kiểm tra nếu tệp **đã được nạp rồi thì bỏ qua** |
| **Mục đích sử dụng phù hợp** | Thành phần giao diện phụ, banner, widget không bắt buộc | Tệp cấu hình, kết nối CSDL, xác thực bắt buộc | Giao diện/tệp bổ trợ chỉ nên xuất hiện 1 lần | **Kết nối CSDL, thư viện hàm, cấu hình cốt lõi** (khuyên dùng phổ biến nhất) |

---

## 3. Minh họa xử lý lỗi

### Trường hợp dùng `include`:
```php
<?php
include 'banner_khuyen_mai.php'; // Nếu tệp không tồn tại -> chỉ báo Warning
echo "Nội dung trang chủ vẫn hiển thị bình thường.";
```

### Trường hợp dùng `require`:
```php
<?php
require 'config/database.php'; // Nếu tệp không tồn tại -> Fatal Error, dừng ngay
echo "Dòng này sẽ KHÔNG được thực thi nếu thiếu database.php.";
```

### Trường hợp tránh lỗi khai báo trùng hàm bằng `require_once`:
```php
<?php
require_once __DIR__ . '/includes/cart.php';
require_once __DIR__ . '/includes/cart.php'; // PHP tự bỏ qua, không báo lỗi redeclare function
```

---

## 4. Kinh nghiệm thực tế & Lưu ý bảo mật (Best Practices)

1. **Luôn dùng `__DIR__` khi chỉ định đường dẫn:**
   - Tránh viết đường dẫn tương đối mơ hồ như `require '../config/database.php';` vì dễ lỗi khi tệp được gọi lồng từ thư mục khác.
   - Nên viết: `require_once __DIR__ . '/../config/database.php';` — luôn tính chính xác từ thư mục chứa tệp hiện tại.
2. **Không bao giờ truyền trực tiếp dữ liệu người dùng vào `include`/`require`:**
   - Nguy hiểm (lỗ hổng **LFI — Local File Inclusion**):
     ```php
     // NGUY HIỂM - KHÔNG DÙNG!
     include $_GET['page'] . '.php';
     ```
   - An toàn (dùng danh sách trắng — **Whitelist**):
     ```php
     $allowed = ['giohang', 'dathang', 'donhang'];
     $page = $_GET['page'] ?? '';
     if (in_array($page, $allowed, true)) {
         require_once __DIR__ . '/pages/' . $page . '.php';
     }
     ```
3. **Nên dùng `require_once` cho file định nghĩa hàm/hằng số/kết nối CSDL**, và `include` cho các khối HTML lặp lại (ví dụ vòng lặp hiển thị thẻ sản phẩm `product_card.php`).
