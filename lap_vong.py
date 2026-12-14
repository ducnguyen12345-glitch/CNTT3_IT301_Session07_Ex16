"""Phát hiện danh sách phát bị lặp vòng: danh sách liên kết đơn, hàm chỉ nhận node đầu."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values, loop_to=None):
    """Có sẵn: tạo danh sách từ một list chuỗi, trả về node đầu. Nếu có loop_to, node cuối trỏ về node ở vị trí loop_to (tính từ 0)."""
    nodes = [Node(value) for value in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if nodes and loop_to is not None:
        nodes[-1].next = nodes[loop_to]
    return nodes[0] if nodes else None

def has_loop_v1(head):
    """Dùng set ghi nhớ node đã đi qua để phát hiện node xuất hiện lại."""
    visited = set()
    current = head

    while current is not None:
        if current in visited:
            return True

        visited.add(current)
        current = current.next

    return False


def has_loop_v2(head):
    """Dùng thuật toán Floyd: slow đi 1 node, fast đi 2 node."""
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False


def count_message(head):
    """Kiểm tra vòng lặp trước, sau đó mới đếm số node an toàn."""
    if head is None:
        return "Danh sách phát đang trống."

    if has_loop_v2(head):
        return "Danh sách phát bị lặp vòng, không thể đếm."

    count = 0
    current = head

    while current is not None:
        count += 1
        current = current.next

    return f"Danh sách phát có {count} bài."



if __name__ == "__main__":
    codes = ["ZM001", "ZM002", "ZM003", "ZM004", "ZM005"]
    normal = build(codes)
    broken = build(codes, loop_to=2)
    circle = build(codes, loop_to=0)
    repeat = build(["ZM001", "ZM002", "ZM001", "ZM002"])
    for name, head in [("Bình thường", normal), ("Cuối trỏ về giữa", broken), ("Cuối trỏ về đầu", circle), ("Có bài lặp lại", repeat), ("Trống", None)]:
        print(name, "|", has_loop_v1(head), "|", has_loop_v2(head), "|", count_message(head))
