# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

| Chức năng                               | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                                        | Trả về trong các bẫy                         |
| --------------------------------------- | ---------------------- | -------------------------------------------------------- | -------------------------------------------- |
| `add_song(code, title)`                 | str                    | thêm bài mới thành công tăng size lên 1 và cập nhật tail | mã đã tồn tại                                |
| `insert_after(after_code, code, title)` | str                    | đã chèm nhạc tại vị trí tăng size lên 1 và cạp nhật tail | trùng mã, không có bài mốc, danh sách rỗng   |
| `move_to_top(code)`                     | str                    | đã đưua bài hát lên đầu và cập nhật head                 | đã ở đầu sẵn, không tìm thấy, danh sách rỗng |
| `to_lines()`                            | không                  | in ra danh sách                                          | danh sách rỗng                               |

## 2. Giải pháp

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự

Phải gán new_node.next = anchor.next trước, rồi mới gán anchor.next = new_node sau
Nếu gán ngược, liên kết từ anchor tới phần danh sách phía sau bị ghi đè mất trước khi new_node.next kịp nối vào, làm rơi phần đuôi hoặc khiến new_node.next trỏ vào chính new_node (tạo vòng lặp vô hạn)

### move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)

Trong danh sách liên kết đơn, cần giữ prev_node (node đứng ngay trước curr_node) để nối prev_node.next = curr_node.next khi gỡ node không nằm ở đầu
Bài ở giữa: sửa prev_node.next = curr_node.next, curr_node.next = self.head, self.head = curr_node.
Bài ở cuối: sửa prev_node.next = curr_node.next, cập nhật self.tail = prev_node , rồi nối curr_node.next = self.head và self.head = curr_node.

## 3. Mã giả

### insert_after

Chuẩn hóa clean_after, clean_code, clean_title.
Nếu clean_code đã tồn tại: trả về thông báo trùng mã.
Duyệt từ head tìm anchor có mã khớp clean_after; nếu không thấy (anchor is None) thì trả về thông báo không tìm thấy bài mốc.
Tạo new_node, gán new_node.next = anchor.next, gán anchor.next = new_node; nếu anchor is tail thì gán tail = new_node; tăng size thêm 1 và trả về thông báo đã chèn.

### move_to_top

Chuẩn hóa clean_code.
Nếu head is None hoặc không tìm thấy clean_code: trả về thông báo không tìm thấy bài trong danh sách phát.
Nếu mã tại head đã là clean_code: trả về thông báo đã ở đầu danh sách phát.
Duyệt giữ prev_node và curr_node tới node khớp clean_code.
Gỡ node: prev_node.next = curr_node.next; nếu curr_node is tail thì tail = prev_node.
Nối lên đầu: curr_node.next = head, head = curr_node; trả về thông báo đã đưa lên đầu.

## 4. Big-O thời gian (n là số bài)

| Chức năng      | Big-O | Lý do                                                                            |
| -------------- | ----- | -------------------------------------------------------------------------------- |
| `add_song`     | O(n)  | Nối vào tail mất O(1), nhưng kiểm tra trùng mã duyệt qua danh sách tối đa n node |
| `insert_after` | O(n)  | Kiểm tra trùng mã và tìm after_code mất tối đa O(n); đổi liên kết tốn O(1)       |
| `move_to_top`  | O(n)  | Tìm node tốn tối đa $O(n)$; gỡ và nối lại con trỏ tốn $O(1)$                     |
| `to_lines`     | O(n)  | Duyệt qua toàn bộ $n$ node để tạo danh sách các dòng đánh số                     |

Trong `move_to_top`: phần tìm tốn O(n), phần gỡ và nối tốn O(1)
