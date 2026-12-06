"""So sánh list lồng nhau và list phẳng cho bãi 200 x 50."""
import platform
import sys
import timeit

ROWS = 200
COLS = 50
READS = 1_000_000

nested = [[None for _ in range(COLS)] for _ in range(ROWS)]
flat = [None] * (ROWS * COLS)
row_index = 137
col_index = 29
flat_index = row_index * COLS + col_index

nested_memory = sys.getsizeof(nested) + sum(sys.getsizeof(row) for row in nested)
flat_memory = sys.getsizeof(flat)
nested_time = min(timeit.repeat(
    "value = nested[row_index][col_index]",
    globals=globals(), number=READS, repeat=5
))
flat_time = min(timeit.repeat(
    "value = flat[row_index * COLS + col_index]",
    globals=globals(), number=READS, repeat=5
))

print(f"Python: {platform.python_version()}")
print(f"Máy: {platform.platform()} | {platform.processor() or 'Không xác định CPU'}")
print(f"Bãi: {ROWS} x {COLS} = {ROWS * COLS:,} ô")
print(f"Số lần đọc: {READS:,} | thời gian: nhỏ nhất trong 5 lần timeit")
print(f"List lồng nhau: {nested_memory:,} bytes | {nested_time:.6f} giây")
print(f"List phẳng:      {flat_memory:,} bytes | {flat_time:.6f} giây")
print(f"Ô được đọc: ({row_index}, {col_index}) | chỉ số phẳng: {flat_index}")
print("Lưu ý: sys.getsizeof ở đây tính shallow size của list ngoài và các list hàng,")
print("không cộng kích thước đối tượng được tham chiếu trong từng ô.")
