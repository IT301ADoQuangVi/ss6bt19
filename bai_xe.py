"""Bãi đỗ xe điện GrabBike nhiều hàng, nhiều cột tại trạm sạc."""


def make_lot(rows, cols):
    """Tạo bãi đỗ có rows hàng và cols cột; mỗi hàng là một list riêng."""
    if type(rows) is not int or type(cols) is not int or rows <= 0 or cols <= 0:
        raise ValueError("Kích thước bãi không hợp lệ")
    return [[None for _ in range(cols)] for _ in range(rows)]


def find(lot, code):
    """Trả về (hàng, cột) của xe hoặc None nếu không tìm thấy."""
    for row_index, row in enumerate(lot):
        for col_index, parked_code in enumerate(row):
            if parked_code == code:
                return row_index, col_index
    return None


def park(lot, code):
    """Đỗ xe vào ô trống đầu tiên; từ chối mã xe đã có hoặc bãi đầy."""
    first_empty = None
    for row_index, row in enumerate(lot):
        for col_index, parked_code in enumerate(row):
            if parked_code == code:
                return None
            if parked_code is None and first_empty is None:
                first_empty = (row_index, col_index)

    if first_empty is None:
        return None

    row_index, col_index = first_empty
    lot[row_index][col_index] = code
    return first_empty


def leave(lot, code):
    """Xóa xe khỏi bãi; trả True nếu tìm thấy xe."""
    spot = find(lot, code)
    if spot is None:
        return False
    row_index, col_index = spot
    lot[row_index][col_index] = None
    return True


def slot_number(lot, row, col):
    """Đổi chỉ số (row, col) thành số ô bắt đầu từ 1."""
    if (type(row) is not int or type(col) is not int
            or row < 0 or col < 0
            or row >= len(lot) or col >= len(lot[row])):
        raise IndexError("Ô ngoài bãi")
    return row * len(lot[row]) + col + 1


def occupancy(lot):
    """Trả về số xe đang đỗ ở từng hàng."""
    counts = []
    for row in lot:
        count = 0
        for code in row:
            if code is not None:
                count += 1
        counts.append(count)
    return counts


if __name__ == "__main__":
    lot = make_lot(2, 3)
    for code in ("XE01", "XE02", "XE03", "XE04"):
        spot = park(lot, code)
        print(f"{code} đỗ tại {spot}, ô số {slot_number(lot, *spot)}")
    print("Đỗ lại XE02:", park(lot, "XE02"))
    print("XE02 rời bãi:", leave(lot, "XE02"), "| XE09 rời bãi:", leave(lot, "XE09"))
    print("XE05 đỗ tại:", park(lot, "XE05"), "| số xe mỗi hàng:", occupancy(lot))
    print("XE06, XE07 đỗ tại:", park(lot, "XE06"), park(lot, "XE07"), "| bãi:", lot)
