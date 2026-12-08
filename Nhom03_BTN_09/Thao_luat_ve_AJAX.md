# BÁO CÁO THẢO LUẬN NHÓM: TÌM HIỂU VỀ KỸ THUẬT AJAX TRONG PHÁT TRIỂN WEB (PHP)

**Môn học:** Lập trình Web  
**Mã bài tập:** BTN_09  
**Nhóm thực hiện:** Nhóm A9 (Dự án AnAn Shop)  
**Danh sách thành viên:** *(Điền họ tên và MSSV các thành viên tại đây)*

---

## 1. Khái niệm AJAX là gì?
* **AJAX** là viết tắt của **Asynchronous JavaScript and XML** (JavaScript và XML bất đồng bộ).
* Đây không phải là một ngôn ngữ lập trình độc lập, mà là một kỹ thuật kết hợp nhiều công nghệ web (HTML/CSS, JavaScript, DOM, XML/JSON và ngôn ngữ phía máy chủ như PHP).
* **Mục đích cốt lõi:** Cho phép trình duyệt (Client) gửi yêu cầu và nhận dữ liệu từ máy chủ (Server) chạy ngầm ở phía sau, sau đó cập nhật lại một phần giao diện trang web **mà không cần tải lại toàn bộ trang (No Page Reload)**.

---

## 2. Cơ chế hoạt động của AJAX kết hợp với PHP
Quá trình xử lý một yêu cầu AJAX diễn ra theo 4 bước cơ bản:
1. **Sự kiện phía Client:** Người dùng thực hiện một hành động trên giao diện (như gõ từ khóa tìm kiếm, bấm chọn danh mục sản phẩm). JavaScript bắt sự kiện này và dùng hàm `fetch()` (hoặc `XMLHttpRequest`) để gửi yêu cầu HTTP ngầm tới tệp xử lý PHP.
2. **Xử lý phía Server (PHP):** Tệp PHP tiếp nhận tham số từ `$_GET` hoặc `$_POST`, kết nối cơ sở dữ liệu MySQL (qua PDO) để truy vấn dữ liệu phù hợp.
3. **Phản hồi dữ liệu (JSON):** Thay vì trả về mã HTML cả trang, PHP thiết lập `header('Content-Type: application/json')` và dùng hàm `json_encode()` để chuyển mảng dữ liệu thành chuỗi **JSON** gửi về cho trình duyệt.
4. **Cập nhật giao diện (DOM):** JavaScript nhận chuỗi JSON, phân tích dữ liệu và thao tác với DOM để hiển thị kết quả mới lên màn hình ngay lập tức.

---

## 3. Ưu điểm và Hạn chế của AJAX

### Ưu điểm
* **Trải nghiệm người dùng (UX) mượt mà:** Trang web phản hồi nhanh, không bị chớp trắng màn hình như khi tải lại trang truyền thống.
* **Tiết kiệm băng thông và tài nguyên:** Chỉ truyền tải dữ liệu thô (JSON) thay vì phải tải lại toàn bộ cấu trúc HTML, CSS, hình ảnh dùng chung (Header, Footer).
* **Xử lý bất đồng bộ:** Người dùng vẫn có thể thao tác trên trang trong lúc trình duyệt đang chờ máy chủ phản hồi.

### Hạn chế
* **Ảnh hưởng tới SEO:** Các công cụ tìm kiếm truyền thống khó thu thập dữ liệu nếu nội dung chỉ được tải bằng JavaScript sau khi mở trang.
* **Nút Back/Forward của trình duyệt:** Vì URL không thay đổi khi gọi AJAX nên người dùng bấm nút Quay lại trên trình duyệt có thể không quay về đúng trạng thái trước đó (nếu không xử lý thêm History API).
* **Phụ thuộc vào JavaScript:** Nếu trình duyệt tắt JavaScript thì tính năng AJAX sẽ không hoạt động.

---

## 4. So sánh phương thức gọi AJAX: `XMLHttpRequest` và `fetch()`

| Tiêu chí | `XMLHttpRequest` (XHR) | `fetch()` API (Hiện đại) |
| :--- | :--- | :--- |
| **Cú pháp** | Dài dòng, sử dụng hàm gọi lại (Callback) dễ gây lồng ghép phức tạp (*Callback Hell*). | Ngắn gọn, hiện đại, hỗ trợ **Promise** và `async/await` dễ đọc, dễ bảo trì. |
| **Xử lý JSON** | Phải tự gọi `JSON.parse(xhr.responseText)`. | Có sẵn phương thức `.json()` tiện lợi. |
| **Theo dõi tiến trình tải** | Hỗ trợ tốt sự kiện `onprogress` (phù hợp khi upload tệp lớn). | Hỗ trợ hạn chế hơn, cần cấu hình thêm. |
| **Khuyến nghị sử dụng** | Dùng cho các hệ thống cũ cần tương thích trình duyệt đời cũ. | **Khuyên dùng** cho mọi dự án web hiện đại. |

---

## 5. Ứng dụng thực tế trong dự án nhóm (AnAn Shop)

Trong dự án website bán hàng **AnAn Shop**, nhóm đã áp dụng kỹ thuật AJAX vào chức năng **lọc sản phẩm theo danh mục và tìm kiếm nhanh** tại tệp `index.php` (từ dòng 58 đến dòng 86):

* **Luồng hoạt động:** Khi người dùng bấm vào thẻ danh mục trên trang chủ, JavaScript chặn hành vi chuyển trang mặc định và gọi `fetch('index.php?ajax=products&danhmuc=...')`.
* **Xử lý tại `index.php`:**
  ```php
  if (isset($_GET['ajax']) && $_GET['ajax'] === 'products') {
      // ... Truy vấn và đóng gói danh sách sản phẩm vào mảng $items ...
      header('Content-Type: application/json; charset=utf-8');
      echo json_encode([
          'success' => true,
          'search' => $search,
          'categoryId' => $categoryId,
          'products' => $items
      ]);
      exit; // Dừng script ngay để tránh lẫn mã HTML bên dưới vào chuỗi JSON
  }
  ```
* **Lưu ý kỹ thuật rút ra:** Khi viết API/Endpoint trả về JSON trong cùng một tệp có chứa mã HTML (như `index.php`), bắt buộc phải có lệnh `exit;` ngay sau `echo json_encode(...)` để đảm bảo dữ liệu trả về là JSON thuần túy, tránh gây lỗi cú pháp (`SyntaxError`) khi JavaScript phân tích dữ liệu.

---

## 6. Kết luận
AJAX là kỹ thuật không thể thiếu để nâng cao tính tương tác và tốc độ cho ứng dụng web PHP. Việc kết hợp **PHP (PDO + `json_encode`)** ở phía máy chủ và **`fetch()` API** ở phía trình duyệt giúp mã nguồn gọn gàng, bảo mật và mang lại trải nghiệm tốt cho người dùng.