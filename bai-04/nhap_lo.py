"""Nhập lô mã đơn giao hàng của Ahamove: phát hiện mã lặp bằng bảng băm, duyệt lô một lượt."""


def make_stock():
    """Có sẵn. Các mã đơn đã có trong hệ thống (list theo thứ tự nhập)."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Có sẵn. Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa; mã đúng có dạng AH và 6 chữ số, sai thì báo lỗi."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách chuỗi "AH000201, ah000202" thành list mã ĐÃ chuẩn hóa, giữ thứ tự và giữ cả mã lặp. Không có mã nào thì báo lỗi."""
    parts = [item.strip() for item in text.split(",") if item.strip()]
    if not parts:
        raise ValueError("Lô không có mã nào")
    return [normalize(item) for item in parts]


def first_duplicate(codes):
    """Lần lặp ĐẦU TIÊN gặp khi duyệt codes từ trái sang: trả (vị trí lần đầu, vị trí lặp), vị trí tính từ 1; không lặp trả None. Duyệt một lượt."""
    seen = {}
    for index, code in enumerate(codes, 1):
        if code in seen:
            return seen[code], index
        seen[code] = index
    return None


def import_batch(stock, known, codes):
    """Nhập lô: mã chưa có (kể cả so với các mã đứng trước trong cùng lô) được thêm vào cuối stock và vào tập known; trả (số mã đã thêm, list mã bị bỏ theo thứ tự gặp)."""
    added = 0
    skipped = []
    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1
    return added, skipped


def position_of(positions, text):
    """positions là từ điển mã -> số thứ tự trong hệ thống (từ 1). Trả số thứ tự của mã (đã chuẩn hóa) hoặc None. Không duyệt list."""
    code = normalize(text)
    return positions.get(code)
