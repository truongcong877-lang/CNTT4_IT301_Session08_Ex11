class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class EditablePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def _normalize_code(self, code):
        return code.strip().upper()

    def _normalize_title(self, title):
        return title.strip()

    def _extract_code(self, value):
        return value.split(" - ", 1)[0]

    def _has_code(self, target_code):
        curr = self.head
        while curr is not None:
            if self._extract_code(curr.value) == target_code:
                return True
            curr = curr.next
        return False

    def add_song(self, code, title):
        clean_code = self._normalize_code(code)
        clean_title = self._normalize_title(title)

        if self._has_code(clean_code):
            return f"Bài {clean_code} đã có trong danh sách phát."

        entry = f"{clean_code} - {clean_title}"
        new_node = Node(entry)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối vào sau tail và cập nhật tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {entry}"

    def insert_after(self, after_code, code, title):
        clean_after = self._normalize_code(after_code)
        clean_code = self._normalize_code(code)
        clean_title = self._normalize_title(title)

        # Kiểm tra trùng mã trước khi tìm bài mốc
        if self._has_code(clean_code):
            return f"Bài {clean_code} đã có trong danh sách phát."

        anchor = self.head
        while anchor is not None and self._extract_code(anchor.value) != clean_after:
            anchor = anchor.next

        if anchor is None:
            return f"Không tìm thấy bài {clean_after} để chèn sau."

        entry = f"{clean_code} - {clean_title}"
        new_node = Node(entry)

        # Nối new_node.next trước để giữ phần đuôi danh sách
        new_node.next = anchor.next
        anchor.next = new_node

        if anchor is self.tail:
            self.tail = new_node

        self.size += 1
        return f"Đã chèn: {entry} (sau {clean_after})"

    def move_to_top(self, code):
        clean_code = self._normalize_code(code)

        if self.head is None:
            return f"Không tìm thấy bài {clean_code} trong danh sách phát."

        if self._extract_code(self.head.value) == clean_code:
            return f"Bài {clean_code} đã ở đầu danh sách phát."

        prev_node = None
        curr_node = self.head
        while (
            curr_node is not None and self._extract_code(curr_node.value) != clean_code
        ):
            prev_node = curr_node
            curr_node = curr_node.next

        if curr_node is None:
            return f"Không tìm thấy bài {clean_code} trong danh sách phát."

        # Gỡ curr_node khỏi vị trí cũ và cập nhật tail nếu gỡ node cuối
        prev_node.next = curr_node.next
        if curr_node is self.tail:
            self.tail = prev_node

        # Đưa chính curr_node lên đầu
        curr_node.next = self.head
        self.head = curr_node

        return f"Đã đưa lên đầu: {curr_node.value}"

    def to_lines(self):
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        curr = self.head
        index = 1
        while curr is not None:
            lines.append(f"{index}. {curr.value}")
            curr = curr.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("zm001", "  Bình minh trên phố  "))
    print(playlist.add_song("ZM002", "Mưa đêm"))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "zm004", "  Phố cũ  "))
    print(playlist.insert_after("zm999", "ZM008", "Bài giả"))
    print(playlist.insert_after("ZM001", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "zm005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("zm001"))
    print(playlist.move_to_top("zm999"))
    print(playlist.move_to_top("ZM006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print(f"Số bài: {playlist.size} | bài cuối: {playlist.tail.value}")
