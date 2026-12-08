# PHÂN TÍCH ÁP DỤNG `require_once` TRONG DỰ ÁN ANAN SHOP

## 1. Cấu trúc tổ chức tệp của dự án
Dự án website bán hàng thời trang **AnAn Shop** được nhóm phân tách thành các thư mục chức năng rõ ràng:
* `/config/database.php`: Thiết lập kết nối cơ sở dữ liệu MySQL thông qua PDO (`$pdo`).
* `/includes/cart.php`: Chứa các hàm xử lý giỏ hàng (`cart_count()`) và các hàm tiện ích xử lý kích cỡ, màu sắc sản phẩm (`parse_product_sizes()`, `parse_product_colors()`, `color_swatch_hex()`).
* `/index.php`: Trang chủ hiển thị danh mục, sản phẩm nổi bật và cung cấp endpoint AJAX lọc sản phẩm.

---

## 2. Vị trí sử dụng cụ thể trong tệp `index.php`
Tại phần đầu của tệp `index.php` (dòng 2 và dòng 3), nhóm sử dụng câu lệnh `require_once`:

```php
<?php
require_once __DIR__ . '/config/database.php';
require_once __DIR__ . '/includes/cart.php';