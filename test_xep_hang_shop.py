from time import perf_counter

from xep_hang_shop import ShopRanking


def test_codes():
    r = ShopRanking()
    assert r.add(" sl103 ", 4) == "Đã thêm SL103: 4 sao"
    assert r.add("SL103", 3) == "Shop đã có: SL103"
    for code in ("SL10", "SL1A4", "SL1001"):
        assert r.add(code.lower(), 7) == f"Mã không hợp lệ: {code}"
    assert r.rank_of(" sl103 ") == "SL103 đứng thứ 1/1"


def test_ties():
    r = ShopRanking()
    for code in ("SL109", "SL101", "SL105"):
        r.add(code, 4.6)
    assert r.top(3) == ["1. SL101 4.6 sao", "2. SL105 4.6 sao", "3. SL109 4.6 sao"]


def test_rating_priority():
    r = ShopRanking()
    r.add("SL101", 5)
    for value in (-1, 5.3):
        error = f"Điểm không hợp lệ: {value}"
        assert r.add("SL101", value) == error
        assert r.add("SL102", value) == error
        assert r.update("SL999", value) == error
        assert r.update("SL101", value) == error
    assert r.top(2) == ["1. SL101 5 sao"]


def test_move():
    r = ShopRanking()
    r.add("SL101", 4)
    r.add("SL105", 3.8)
    assert r.update(" sl105 ", 4.95) == "Đã cập nhật SL105: 3.8 -> 4.95 sao"
    assert r.top(3) == ["1. SL105 4.95 sao", "2. SL101 4 sao"]
    assert r.update("SL105", 0) == "Đã cập nhật SL105: 4.95 -> 0 sao"
    assert r.top(3) == ["1. SL101 4 sao", "2. SL105 0 sao"]
    r.update("SL105", 4)
    assert r.rank_of("SL105") == "SL105 đứng thứ 2/2"


def test_queries():
    r = ShopRanking()
    assert r.top(3) == []
    r.add("SL101", 4)
    assert r.top(-1) == r.top(0) == []
    assert r.top(10) == ["1. SL101 4 sao"]
    assert r.update(" sl999 ", 4) == "Không có shop SL999"
    assert r.rank_of(" sl777 ") == "Không có shop SL777"


def test_large():
    start = perf_counter()
    r = ShopRanking()
    for i in range(1000):
        r.add(f"SL{i:03d}", 0)
    for rating in (5, 4):
        for i in range(999, -1, -1):
            r.update(f"SL{i:03d}", rating)
        assert r.top(1001) == [f"{i+1}. SL{i:03d} {rating} sao" for i in range(1000)]
    elapsed = perf_counter() - start
    print(f"{elapsed:.4f} s")
    assert elapsed < 3
