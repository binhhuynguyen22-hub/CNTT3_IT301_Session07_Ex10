"""Lịch sử nghe gần đây: danh sách liên kết đôi, bài vừa nghe nằm ở đầu. Mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class RecentHistory:
    def __init__(self, limit=4):
        self.head = None
        self.tail = None
        self.size = 0
        self.limit = limit

    def _remove_node(self, node):
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        node.prev = None
        node.next = None
        self.size -= 1

    def _add_to_head(self, node):
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            node.prev = None
            node.next = self.head
            self.head.prev = node
            self.head = node

        self.size += 1

    def record(self, code, title):
        """Ghi nhận một lượt nghe."""
        code = code.strip().upper()
        title = title.strip()

        current = self.head

        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                if current is self.head:
                    return f"Bài {code} đang ở đầu lịch sử."

                value = current.value
                self._remove_node(current)
                self._add_to_head(current)

                return f"Đã đưa lên đầu: {value}"

            current = current.next

        value = f"{code} - {title}"
        node = Node(value)
        self._add_to_head(node)

        if self.size > self.limit:
            oldest = self.tail.value
            self._remove_node(self.tail)
            return f"Đã ghi: {value} (bỏ bài cũ nhất: {oldest})"

        return f"Đã ghi: {value}"

    def remove_song(self, code):
        """Xóa một bài khỏi lịch sử."""
        code = code.strip().upper()
        current = self.head

        while current is not None:
            if current.value.split(" - ", 1)[0] == code:
                value = current.value
                self._remove_node(current)
                return f"Đã xóa khỏi lịch sử: {value}"

            current = current.next

        return f"Không tìm thấy bài {code} trong lịch sử."

    def to_lines(self):
        """Trả về list các dòng, bài vừa nghe gần nhất đứng trước."""
        if self.head is None:
            return ["Chưa có lịch sử nghe."]

        result = []
        current = self.head
        index = 1

        while current is not None:
            result.append(f"{index}. {current.value}")
            current = current.next
            index += 1

        return result

    def to_lines_oldest_first(self):
        """Trả về list các dòng, bài nghe lâu nhất đứng trước."""
        if self.tail is None:
            return ["Chưa có lịch sử nghe."]

        result = []
        current = self.tail
        index = 1

        while current is not None:
            result.append(f"{index}. {current.value}")
            current = current.prev
            index += 1

        return result


if __name__ == "__main__":
    history = RecentHistory(limit=4)
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("  zm002 ", " Mưa đêm "))
    print(history.record("ZM003", "Đường về nhà"))
    print(history.record("zm001", "Bình minh trên phố"))
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("ZM004", "Phố cũ"))
    print(history.record("ZM005", "Gió qua thềm"))

    for line in history.to_lines():
        print(line)

    print("Từ cũ đến mới:")
    for line in history.to_lines_oldest_first():
        print(line)

    print("Số bài trong lịch sử:", history.size)
    print(history.remove_song("ZM999"))
    print(history.remove_song("zm003"))
    print(history.remove_song("ZM005"))

    for line in history.to_lines():
        print(line)

    print("Bài cũ nhất:", history.tail.value)
