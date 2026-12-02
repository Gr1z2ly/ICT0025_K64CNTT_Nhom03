# Ứng dụng `INCLUDE` và `REQUIRE` trong dự án AnAn Shop

**Ngày thực hiện:** 02/12/2026  
**Kho mã nguồn:** `ANAN_SHOP`

---

## 1. Hiện trạng áp dụng `require_once` trong AnAn Shop

Trong dự án **AnAn Shop**, nhóm đã áp dụng `require_once` kết hợp hằng số `__DIR__` cho toàn bộ các thành phần cốt lõi (CSDL và giỏ hàng):

| Tệp trong dự án | Câu lệnh đang sử dụng | Lý do chọn `require_once` |
| :--- | :--- | :--- |
| `index.php` | `require_once __DIR__ . '/config/database.php';`<br>`require_once __DIR__ . '/includes/cart.php';` | Không có kết nối PDO (`$pdo`) hoặc hàm giỏ hàng thì trang chủ không thể tải sản phẩm hay đếm giỏ hàng. |
| `pages/chitiet.php` | `require_once __DIR__ . '/../config/database.php';`<br>`require_once __DIR__ . '/../includes/cart.php';` | Cần truy vấn chi tiết sản phẩm, size, màu sắc và gọi `parse_product_sizes()`, `parse_product_colors()`. |
| `pages/giohang.php` | `require_once __DIR__ . '/../config/database.php';`<br>`require_once __DIR__ . '/../includes/cart.php';` | Cần `session_start()` và các hàm `cart_key()`, `cart_parse_key()`, `cart_total_for_product()`. |
| `pages/dathang.php` | `require_once __DIR__ . '/../config/database.php';`<br>`require_once __DIR__ . '/../includes/cart.php';` | Bắt buộc có kết nối CSDL để chạy Transaction + `FOR UPDATE` trừ tồn kho an toàn. |
| `pages/donhang.php` | `require_once __DIR__ . '/../config/database.php';`<br>`require_once __DIR__ . '/../includes/cart.php';` | Cần truy vấn trạng thái đơn hàng và màu sắc sản phẩm. |
| `pages/thanhcong.php` | `require_once __DIR__ . '/../config/database.php';`<br>`require_once __DIR__ . '/../includes/cart.php';` | Cần hiển thị hóa đơn vừa đặt từ CSDL. |
| `admin/index.php` & `admin/sanpham.php` | `require_once __DIR__ . '/../config/database.php';` | Quản trị đơn hàng, hoàn tồn kho khi hủy đơn và quản lý sản phẩm bắt buộc cần kết nối CSDL. |

---

## 2. Tại sao KHÔNG dùng `include` cho `database.php` và `cart.php`?

- Nếu dùng `include` mà `config/database.php` bị thiếu hoặc sai đường dẫn, PHP chỉ hiện cảnh báo rồi **vẫn chạy tiếp** xuống dòng `$pdo->prepare(...)` và gây lỗi khó kiểm soát (`Call to a member function prepare() on null`).
- Nếu dùng `require` (không có `_once`), khi tệp A gọi `cart.php` và tệp B cũng gọi `cart.php`, PHP sẽ báo lỗi **Fatal error: Cannot redeclare cart_count()**.
- Do đó **`require_once __DIR__ . '/...'`** là lựa chọn chính xác và an toàn nhất.

---

## 3. Kế hoạch tối ưu tiếp theo bằng `include` / `require_once`

Qua buổi thảo luận, nhóm nhận thấy vẫn còn một số đoạn mã lặp lại giữa các trang và đề xuất tái cấu trúc (refactor) ở giai đoạn tiếp theo:

1. **Tách hàm dùng chung vào `includes/functions.php` (dùng `require_once`):**
   - Gom các hàm `e()`, `money()`, `categoryIcon()`, `productIcon()` đang lặp lại ở nhiều tệp về một chỗ duy nhất.
2. **Tách phần đầu trang và chân trang vào `includes/header.php` và `includes/footer.php` (dùng `include`):**
   - Hiện tại thanh Header (logo `AnAn Shop`, menu `Đơn hàng`, giỏ hàng) và Footer đang được viết lại ở từng trang.
   - Khi tách ra và nhúng bằng `include __DIR__ . '/includes/header.php';`, việc sửa logo, thêm mục menu hay đổi font chữ (`Be Vietnam Pro`) chỉ cần làm đúng 1 lần.
