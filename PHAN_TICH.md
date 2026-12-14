# Phân tích và thiết kế: lịch sử "Nghe gần đây"

## 1. Input / Output

| Chức năng                 | Dữ liệu đầu vào                          | Kết quả khi hợp lệ                                              | Trường hợp đặc biệt                                                                                       |
| ------------------------- | ---------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| `record(code, title)`     | `code`: mã bài hát; `title`: tên bài hát | Thêm bài hát vào đầu lịch sử và trả về thông báo                | Nếu bài đã ở đầu: không thay đổi. Nếu bài đã tồn tại: chuyển lên đầu. Nếu vượt giới hạn: xóa bài cũ nhất. |
| `remove_song(code)`       | `code`: mã bài hát cần xóa               | Xóa bài hát và trả về thông báo                                 | Nếu không tìm thấy: trả về thông báo không tìm thấy.                                                      |
| `to_lines()`              | Không có                                 | Trả về danh sách chuỗi hiển thị lịch sử từ mới nhất đến cũ nhất | Nếu danh sách rỗng: `["Chưa có lịch sử nghe."]`                                                           |
| `to_lines_oldest_first()` | Không có                                 | Trả về danh sách chuỗi hiển thị lịch sử từ cũ nhất đến mới nhất | Nếu danh sách rỗng: `["Chưa có lịch sử nghe."]`                                                           |

## 2. Giải pháp

Sử dụng hai hàm phụ _remove_node(node) và _add_to_head(node) để tránh lặp lại các đoạn code cập nhật liên kết.

- _remove_node(node): Gỡ một node khỏi danh sách, tự xử lý các trường hợp node đầu, giữa, cuối hoặc node duy nhất.
- _add_to_head(node): Đưa node vào đầu danh sách và cập nhật các con trỏ liên quan.
- Khi một bài hát đã tồn tại, chỉ di chuyển node cũ lên đầu, không tạo node mới.
- Khi thêm bài hát mới, nếu số lượng vượt limit, xóa node ở tail.

### Hình vẽ bốn trường hợp gỡ node và các liên kết phải sửa

| Trường hợp    | Liên kết phải sửa                                                 |
| ------------- | ----------------------------------------------------------------- |
| Node ở đầu    | Cập nhật head = node.next, sau đó đặt head.prev = None.           |
| Node ở giữa   | Cập nhật node.prev.next =node.next và node.next.prev = node.prev. |
| Node ở cuối   | Cập nhật tail = node.prev, sau đó đặt `tail.next = None.          |
| Node duy nhất | Đặt head = None và tail = None.                                   |

## 3. Mã giả của record (đủ bốn nhánh)
Hàm record(code, title):

    Bước 1: Chuẩn hóa dữ liệu
        code = code.strip().upper()
        title = title.strip()
    Bước 2: Duyệt danh sách tìm bài hát có mã code
    Bước 3: Nếu tìm thấy node
        Nhánh 1: Node đang ở đầu
            Trả về "Bài CODE đang ở đầu lịch sử."
        Nhánh 2: Node nằm giữa danh sách
            Gỡ node khỏi vị trí hiện tại
            Đưa node lên đầu danh sách
            Trả về "Đã đưa lên đầu: CODE - TITLE"
        Nhánh 3: Node đang ở cuối
            Gỡ node khỏi vị trí hiện tại
            Đưa node lên đầu danh sách
            Trả về "Đã đưa lên đầu: CODE - TITLE"
    Bước 4: Nếu không tìm thấy bài hát
        Nhánh 4: Bài hát chưa tồn tại
            Tạo node mới chứa "CODE - TITLE"
            Thêm node vào đầu danh sách
    Bước 5: Kiểm tra giới hạn
        Nếu size > limit:
            Lưu thông tin node tail
            Gỡ node tail khỏi danh sách
            Trả về thông báo đã ghi và bài hát cũ nhất bị xóa.

    Bước 6: Nếu không vượt giới hạn
        Trả về "Đã ghi: CODE - TITLE"
## 4. Big-O thời gian (n là số bài trong lịch sử)

| Chức năng               | Big-O | Lý do                                                |
| ----------------------- | ----- | ---------------------------------------------------- |
| `record`                | O(n)  | Phải duyệt danh sách để tìm bài hát theo mã.         |
| `remove_song`           | O(n)  | Phải duyệt danh sách để tìm node cần xóa.            |
| `to_lines`              | O(n)  | Duyệt từ head đến tail để tạo danh sách kết quả. |
| `to_lines_oldest_first` | O(n)  | Duyệt từ tail về head để tạo danh sách kết quả.  |

Trong `record`:
Bước O(n) là duyệt danh sách để tìm bài hát có mã tương ứng.
- Bước O(1) là tạo node mới, gỡ node khỏi danh sách, đưa node lên đầu và xóa node cũ nhất ở tail khi vượt giới hạn.
- Việc cập nhật các con trỏ prev, next, head, tail đều là O(1).