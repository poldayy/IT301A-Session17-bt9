def normalize(code):
    return code.strip().upper()


def is_valid_code(code):
    return (len(code) == 5 and code.startswith("SL")
            and code[2:].isascii() and code[2:].isdigit())


def comes_before(a, b):
    return a[1] > b[1] or (a[1] == b[1] and a[0] < b[0])


class ShopRanking:
    def __init__(self):
        self.board = []
        self.codes = set()  # Kiểm tra mã đã có trong O(1) trung bình.

    def _place(self, code, rating):
        shop = (code, rating)
        self.board.append(shop)
        i = len(self.board) - 1
        # Chỉ dịch những shop phải đứng sau shop mới, tối đa n lần.
        while i > 0 and comes_before(shop, self.board[i - 1]):
            self.board[i] = self.board[i - 1]
            i -= 1
        self.board[i] = shop

    def _find_index(self, code):
        # Bảng xếp theo điểm nên phải dò tuyến tính theo mã.
        for i, (shop_code, _) in enumerate(self.board):
            if shop_code == code:
                return i
        return None

    def add(self, code, rating):
        code = normalize(code)
        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"
        if not 0 <= rating <= 5:
            return f"Điểm không hợp lệ: {rating}"
        if code in self.codes:
            return f"Shop đã có: {code}"
        self._place(code, rating)
        self.codes.add(code)
        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        if not 0 <= rating <= 5:
            return f"Điểm không hợp lệ: {rating}"
        code = normalize(code)
        index = self._find_index(code)
        if index is None:
            return f"Không có shop {code}"
        # Bỏ bản cũ để phần còn lại vẫn có thứ tự. Tập mã không đổi.
        _, old_rating = self.board.pop(index)
        self._place(code, rating)
        return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

    def top(self, k):
        result = []
        for i in range(min(k, len(self.board))):
            code, rating = self.board[i]
            result.append(f"{i + 1}. {code} {rating} sao")
        return result

    def rank_of(self, code):
        code = normalize(code)
        index = self._find_index(code)
        if index is None:
            return f"Không có shop {code}"
        return f"{code} đứng thứ {index + 1}/{len(self.board)}"


if __name__ == "__main__":
    ranking = ShopRanking()
    for code, rating in [("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6),
                         ("SL1A4", 4), ("SL104", 5.3), (" sl101 ", 4.8),
                         ("SL105", 3.8)]:
        print(ranking.add(code, rating))
    for line in ranking.top(3):
        print(line)
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4))
    print(ranking.rank_of("SL103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
