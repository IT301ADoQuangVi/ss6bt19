# Phân tích và thiết kế: bãi đỗ xe điện GrabBike nhiều hàng

## 1. Input / Output

| Hàm | Đầu vào | Kết quả thông thường | Trường hợp biên / bẫy |
|---|---|---|---|
| `make_lot(rows, cols)` | Hai số nguyên dương `rows`, `cols` | Ma trận `rows × cols`, mọi ô là `None` | Nếu một kích thước không phải `int` hoặc không dương, ném `ValueError("Kích thước bãi không hợp lệ")`. Dùng `type(x) is int` để cả `2.0`, chuỗi và `bool` đều không được nhận. |
| `find(lot, code)` | Bãi và mã xe | `(row, col)` nếu có xe | Trả `None` nếu không có xe. Duyệt theo hàng rồi cột. |
| `park(lot, code)` | Bãi và mã xe mới | Đặt mã xe vào ô trống đầu tiên và trả `(row, col)` | Xe trùng hoặc bãi đầy: trả `None`, không thay đổi bãi. Vẫn phải quét hết phần còn lại sau khi thấy ô trống đầu tiên để chắc chắn mã xe chưa tồn tại. |
| `leave(lot, code)` | Bãi và mã xe | Xóa xe, trả `True` | Không tìm thấy: trả `False`, bãi không đổi. Ô được xóa trở thành `None` và được ưu tiên ở lượt đỗ sau. |
| `slot_number(lot, row, col)` | Bãi, chỉ số hàng và cột bắt đầu từ 0 | Số ô bắt đầu từ 1 | Chỉ số không phải số nguyên hoặc nằm ngoài bãi: ném `IndexError("Ô ngoài bãi")`. |
| `occupancy(lot)` | Bãi | List số xe ở từng hàng, ví dụ `[3, 1]` | Hàng trống cho kết quả `0`. Đếm trực tiếp từng hàng, không gộp cả bãi thành list mới. |

Mã xe được giả định là chuỗi không rỗng và `None` dành riêng cho ô trống.

## 2. Sơ đồ tham chiếu; kiểm chứng bằng `is`

### Cách sai: `[[None] * 3] * 2`

```text
lot ──► [ ──► HÀNG A, ──► HÀNG A ]
                 │
                 └──► [None, None, None]
```

Hai phần tử của list ngoài cùng trỏ đến cùng một list hàng. Kiểm chứng:

```python
wrong = [[None] * 3] * 2
print(wrong[0] is wrong[1])  # True
wrong[0][1] = "XE01"
print(wrong)                 # [[None, 'XE01', None], [None, 'XE01', None]]
```

### Cách dùng: tạo một list mới cho mỗi hàng

```text
lot ──► [ ──► HÀNG 0, ──► HÀNG 1 ]
                 │              │
                 ▼              ▼
          [None,None,None] [None,None,None]
```

```python
lot = [[None for _ in range(3)] for _ in range(2)]
print(lot[0] is lot[1])  # False
lot[0][1] = "XE01"
print(lot)               # [[None, 'XE01', None], [None, None, None]]
```

List ngoài chứa hai tham chiếu khác nhau. Vì vậy, thay đổi một hàng không làm thay đổi hàng còn lại.

## 3. Công thức số ô và công thức ngược

Với bãi có `C` cột, chỉ số hàng `r` và cột `c` đều bắt đầu từ 0:

- Số ô in trên vạch sơn: `slot = r * C + c + 1`.
- Từ số ô `slot` về chỉ số: `r = (slot - 1) // C`, `c = (slot - 1) % C`.

Kiểm tra bãi 3 × 4 (`C = 4`):

- `(1, 0)` → `1 * 4 + 0 + 1 = 5`.
- `(2, 3)` → `2 * 4 + 3 + 1 = 12`.
- Ô số `5` → `r = 4 // 4 = 1`, `c = 4 % 4 = 0`, tức `(1, 0)`.
- Ô số `12` → `r = 11 // 4 = 2`, `c = 11 % 4 = 3`, tức `(2, 3)`.

## 4. Số ô phải xét trong `park`; duyệt một lần

Đặt `N = R × C` là tổng số ô.

Nếu viết `park` bằng cách gọi `find` trước rồi duyệt lại để tìm chỗ trống, trường hợp xấu nhất có thể xét `N` ô để tìm xe (hoặc xác nhận xe không có), sau đó xét thêm `N` ô để tìm chỗ trống. Tổng tối đa xấp xỉ `2N` lần xét ô, tức `O(RC)` nhưng có hằng số lớn hơn.

Cách triển khai ở đây chỉ duyệt một lượt: với mỗi ô, nếu mã xe bằng `code` thì từ chối ngay; đồng thời ghi nhớ tọa độ ô `None` đầu tiên. Sau khi quét xong, nếu không gặp mã trùng thì đặt xe vào ô trống đã ghi nhớ. Vì phải xác nhận không có mã xe trùng, trường hợp xấu nhất vẫn xét đủ `R × C` ô, nhưng mỗi ô chỉ xét một lần. Nếu gặp xe trùng thì có thể dừng sớm.

## 5. Độ phức tạp

Ký hiệu `R` là số hàng, `C` là số cột, `N = R × C`.

| Hàm | Thời gian xấu nhất | Bộ nhớ phụ |
|---|---:|---:|
| `make_lot(R, C)` | `O(RC)` để tạo các ô | `O(RC)` cho bãi được tạo |
| `find(lot, code)` | `O(RC)` | `O(1)` |
| `park(lot, code)` | `O(RC)` | `O(1)` để lưu tọa độ ô trống đầu tiên |
| `leave(lot, code)` | `O(RC)` do gọi tìm xe | `O(1)` |
| `slot_number(lot, row, col)` | `O(1)` | `O(1)` |
| `occupancy(lot)` | `O(RC)` | `O(R)` cho list kết quả |

Bản thân bãi dùng `O(RC)` tham chiếu ô, cộng `O(R)` tham chiếu hàng. Các mã xe dạng chuỗi còn chiếm bộ nhớ riêng, không tính vào số tham chiếu của cấu trúc list.

## Nghiên cứu mở rộng: list lồng nhau và list phẳng

### Hai cách lưu bảng hai chiều

**List lồng nhau** lưu list ngoài chứa `R` tham chiếu đến các list hàng. Truy cập ô bằng `grid[row][col]`. Cách này biểu diễn trực quan từng hàng, dễ duyệt theo hàng và có thể tạo các hàng độc lập.

**List phẳng** lưu toàn bộ `R × C` phần tử trong một list duy nhất. Ô `(row, col)` được truy cập bằng chỉ số `row * cols + col`. Công thức ngược là `row = index // cols`, `col = index % cols`. Dữ liệu tham chiếu của các ô nằm liên tiếp trong cùng một list, không cần list con cho từng hàng.

### Cách chạy thử và kết quả đo

Chạy `python nghien_cuu.py`. Chương trình tạo hai cấu trúc 200 × 50, dùng `sys.getsizeof` để cộng kích thước list ngoài với các list hàng ở cách lồng nhau, và đo truy cập cùng một ô một triệu lần bằng `timeit` (lấy thời gian nhỏ nhất trong năm lần chạy). Kết quả phụ thuộc phiên bản Python và máy chạy, nên số đo trên máy chấm có thể khác.

| Cách lưu | Bộ nhớ (byte) | 1 triệu lần đọc (giây) |
|---|---:|---:|
| Lồng nhau | 96,056 | 0.017298 |
| Phẳng | 80,056 | 0.034115 |

Đo trên Python 3.13.5, Linux x86_64, CPU Intel Xeon Platinum 8573C (3 CPU khả dụng). `sys.getsizeof` đo kích thước trực tiếp của các list, không tự cộng kích thước các đối tượng được list tham chiếu đến. Trong thử nghiệm, mọi ô đều chứa `None`, vì vậy phép đo tập trung vào phần chứa tham chiếu. List phẳng thường tiết kiệm phần overhead của các list hàng và truy cập bằng một phép tính chỉ số; list lồng nhau phải truy cập qua hai chỉ số nhưng diễn đạt hàng/cột tự nhiên hơn. Chênh lệch thời gian nhỏ có thể thay đổi theo môi trường, nên không nên kết luận chỉ từ một lần đo.

**Lựa chọn cho trạm sạc:** chọn list lồng nhau. Bản đồ bãi đỗ được tổ chức theo hàng và cột, các thao tác nghiệp vụ thường quét từng hàng, đếm xe theo hàng và trả tọa độ `(row, col)`. Cấu trúc này giúp code dễ đọc, dễ bảo trì và giảm nhầm lẫn khi thao tác. Nếu bài toán cần tối ưu bộ nhớ ở quy mô lớn hoặc làm việc với thư viện số học, list phẳng/array chuyên dụng có thể phù hợp hơn.

### Nguồn tham khảo

1. Python Documentation, *Built-in Types: Lists*: https://docs.python.org/3/tutorial/datastructures.html
2. Python Documentation, *`sys.getsizeof`*: https://docs.python.org/3/library/sys.html#sys.getsizeof
3. Python Documentation, *`timeit`*: https://docs.python.org/3/library/timeit.html
