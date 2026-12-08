# BÁO CÁO THẢO LUẬN NHÓM - BÀI TẬP NHÓM 09 
**Chủ đề:** Tìm hiểu và vận dụng `include`, `require`, `include_once`, `require_once` trong PHP

---

## 1. Mục đích của việc nhúng tệp trong PHP
Trong phát triển ứng dụng web với PHP, việc chia nhỏ mã nguồn thành nhiều tệp độc lập (như tệp cấu hình CSDL, tệp hàm dùng chung, tệp giao diện header/footer) giúp:
* **Tái sử dụng mã nguồn (DRY - Don't Repeat Yourself):** Tránh viết lặp lại cùng một đoạn mã ở nhiều trang.
* **Dễ bảo trì và nâng cấp:** Khi cần sửa thông tin kết nối CSDL hoặc thanh điều hướng, chỉ cần chỉnh sửa tại một tệp duy nhất.
* **Phân chia công việc nhóm hiệu quả:** Mỗi thành viên phụ trách một mô-đun độc lập mà ít gây xung đột mã nguồn (Git conflict).

---

## 2. So sánh chi tiết 4 câu lệnh nhúng tệp

| Tiêu chí so sánh | `include` | `require` | `include_once` | `require_once` |
| :--- | :--- | :--- | :--- | :--- |
| **Mức độ xử lý lỗi khi không tìm thấy tệp** | Chỉ phát sinh cảnh báo (**Warning**) và **tiếp tục thực thi** các dòng mã phía sau. | Phát sinh lỗi nghiêm trọng (**Fatal Error**) và **dừng chương trình ngay lập tức**. | Giống `include` (Warning và chạy tiếp). | Giống `require` (Fatal Error và dừng ngay). |
| **Kiểm tra trùng lặp tệp** | **Không kiểm tra.** Gọi bao nhiêu lần sẽ nạp lại bấy nhiêu lần. | **Không kiểm tra.** Gọi bao nhiêu lần sẽ nạp lại bấy nhiêu lần. | **Có kiểm tra.** Nếu tệp đã được nạp trước đó thì sẽ bỏ qua. | **Có kiểm tra.** Nếu tệp đã được nạp trước đó thì sẽ bỏ qua. |
| **Rủi ro khi nạp trùng tệp chứa hàm/Class** | Gây lỗi `Cannot redeclare function/class` nếu gọi nhiều lần. | Gây lỗi `Cannot redeclare function/class` nếu gọi nhiều lần. | An toàn, tránh được lỗi khai báo trùng lặp. | An toàn, tránh được lỗi khai báo trùng lặp. |
| **Trường hợp sử dụng phù hợp** | Các thành phần giao diện phụ trợ (banner, sidebar, footer) mà nếu thiếu thì trang vẫn chạy được. | Các tệp cấu hình cốt lõi bắt buộc phải có nhưng không chứa định nghĩa hàm/class. | Các thành phần giao diện chỉ được phép xuất hiện một lần trên trang. | **Các tệp hệ thống quan trọng** như kết nối CSDL, kiểm tra đăng nhập, thư viện hàm dùng chung. |

---

## 3. Quy tắc thực hành tốt (Best Practices) được nhóm thống nhất
1. **Sử dụng hằng số `__DIR__` khi khai báo đường dẫn:**
   * Thay vì viết đường dẫn tương đối dễ gây lỗi khi gọi từ các thư mục con khác nhau (ví dụ: `require_once 'config/database.php';`), nhóm thống nhất sử dụng `__DIR__` để lấy đường dẫn tuyệt đối của thư mục hiện hành:
```php
require_once __DIR__ . '/config/database.php';