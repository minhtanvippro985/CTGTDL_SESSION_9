"""Nghiệp vụ bảng thông báo đơn hàng của ứng dụng Tiki.

Thông báo mới nhất đứng đầu. Bảng thông báo là danh sách liên kết đơn có head và size. Không dùng list Python để lưu bảng.
Các hàm đo so sánh với list Python bằng timeit.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sách liên kết đơn có head và size."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        self.head = Node(value, self.head)
        self.size += 1

    def get(self, index):
        if not (0 <= index < self.size):
            raise IndexError("Chỉ số ngoài phạm vi")
        curr = self.head
        for _ in range(index):
            curr = curr.next
        return curr.value

    def remove_at(self, index):
        if not (0 <= index < self.size):
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            val = self.head.value
            self.head = self.head.next
            self.size -= 1
            return val
        prev = self.head
        for _ in range(index - 1):
            prev = prev.next
        target = prev.next
        prev.next = target.next
        self.size -= 1
        return target.value


def make_feed():
    """Có sẵn. Bảng mẫu: thêm lần lượt 5 thông báo, thông báo thêm sau cùng đứng đầu."""
    feed = NoticeFeed()
    for text in [
        "TK1001 đã xác nhận",
        "TK1001 đang giao",
        "TK1002 đã xác nhận",
        "TK1001 đã giao",
        "TK1003 đã xác nhận",
    ]:
        feed.add_first(text)
    return feed


def push(feed, text):
    cleaned = text.strip()
    if not (1 <= len(cleaned) <= 60):
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")
    feed.add_first(cleaned)
    return cleaned


def parse_count(text, low, high, message):
    """Có sẵn. Số nguyên trong [low, high], sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed, k_text):
    """k thông báo mới nhất (k là số nguyên dương; k lớn hơn size thì lấy tất cả) dưới dạng list, duyệt một lần từ head.
    k sai báo ValueError("Số thông báo phải là số nguyên dương")."""
    k = parse_count(k_text, 1, 10**9, "Số thông báo phải là số nguyên dương")
    result = []
    curr = feed.head
    count = 0
    while curr is not None and count < k:
        result.append(curr.value)
        curr = curr.next
        count += 1
    return result


def notice_at(feed, i_text):
    """Thông báo thứ i (đếm từ 1, mới nhất là 1); ngoài 1..size báo ValueError("Thứ tự phải từ 1 đến <size>")."""
    if feed.size == 0:
        raise ValueError("Thứ tự phải từ 1 đến 0")
    i = parse_count(i_text, 1, feed.size, f"Thứ tự phải từ 1 đến {feed.size}")
    return feed.get(i - 1)


def bench_front(sizes, number=1):
    """Với từng n: thời gian (ms) thêm n thông báo vào đầu một list rỗng bằng insert(0, ...) và vào một NoticeFeed rỗng.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    results = []
    for n in sizes:
        msgs = [f"Đơn hàng #{idx}" for idx in range(n)]

        def run_list_insert():
            lst = []
            for m in msgs:
                lst.insert(0, m)

        def run_feed_insert():
            feed = NoticeFeed()
            for m in msgs:
                feed.add_first(m)

        list_ms = timeit.timeit(run_list_insert, number=number) * 1000
        ll_ms = timeit.timeit(run_feed_insert, number=number) * 1000
        results.append((n, list_ms, ll_ms))
    return results


def bench_index(sizes, probes=200, number=1):
    """Với từng n: dựng list và NoticeFeed n phần tử (không tính giờ), rồi đo (ms) đọc probes vị trí rải đều 0..n-1
    bằng items[i] và bằng feed.get(i). Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    results = []
    for n in sizes:
        msgs = [f"Đơn hàng #{idx}" for idx in range(n)]
        lst = list(msgs)
        feed = NoticeFeed()
        for m in reversed(msgs):
            feed.add_first(m)

        if n == 0 or probes <= 0:
            indices = []
        elif probes == 1:
            indices = [0]
        else:
            indices = [int(round(idx * (n - 1) / (probes - 1))) for idx in range(probes)]

        def run_list_get():
            for idx in indices:
                _ = lst[idx]

        def run_feed_get():
            for idx in indices:
                _ = feed.get(idx)

        list_ms = timeit.timeit(run_list_get, number=number) * 1000
        ll_ms = timeit.timeit(run_feed_get, number=number) * 1000
        results.append((n, list_ms, ll_ms))
    return results