# PHÂN TÍCH LỖI insert – lo_trinh.py

## 1. Chạy tay insert(1, "Chợ Lớn") với mã cũ
Trước khi chèn: `_size = 3`, `_capacity = 4`, `_data = [Đón khách, Bến Thành, Sân bay, None]`.

| Vòng | j | Phép gán | _data sau vòng | moves |
|---|---|---|---|---|
| 1 | 1 | data[2] = data[1] | [Đón khách, Bến Thành, **Bến Thành**, None] | 1 |
| 2 | 2 | data[3] = data[2] | [Đón khách, Bến Thành, Bến Thành, Bến Thành] | 2 |
| Gán | | data[1] = "Chợ Lớn" | [Đón khách, Chợ Lớn, Bến Thành, Bến Thành] | 2 |

Vòng 1 làm mất "Sân bay": ô 2 bị ghi đè bằng "Bến Thành" khi "Sân bay" chưa kịp dịch sang ô 3. Vòng lặp đi từ đầu tới nên mỗi bước ghi đè phần tử kế tiếp.

## 2. Vòng dịch đúng chiều
```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
```
Chạy tay insert(1, "Chợ Lớn"), size = 3:
- j = 3: data[3] = data[2] → [Đón khách, Bến Thành, Sân bay, Sân bay], moves = 1
- j = 2: data[2] = data[1] → [Đón khách, Bến Thành, Bến Thành, Sân bay], moves = 2
- Gán data[1] = "Chợ Lớn" → [Đón khách, Chợ Lớn, Bến Thành, Sân bay]

Số lần dịch = n − i = 3 − 1 = 2.

## 3. Vì sao lần chèn thứ hai báo IndexError
Sau lần chèn đầu: `_size = 4`, `_capacity = 4` (vùng lưu trữ đã đầy). Mã cũ không gọi `_resize`, nên khi j = 3 chạy `self._data[4] = self._data[3]` thì chỉ số 4 vượt `_capacity` → IndexError.

## 4. Xử lý chỉ số âm
- Mã cũ chỉ chặn `index > size`, không xử lý số âm. Với index = -1, `range(-1, size)` bắt đầu từ j = -1: `data[0] = data[-1]` làm mất "Đón khách", rồi dịch sai cả mảng.
- Theo đặc tả: index = -1 → `index + size` = size − 1 (chèn trước điểm cuối). Với lộ trình 4 điểm thì thành chỉ số 3.
- index = -99 (nhỏ hơn -len) → chèn đầu, tức chỉ số 0.

## 5. Số tham chiếu phải dịch (lộ trình 6 điểm)
| Chỉ số chèn | Số lần dịch (n − i) |
|---|---|
| 0 | 6 |
| 2 | 4 |
| len = 6 | 0 |

Big-O của insert: trường hợp xấu nhất O(n) (chèn vào đầu), trường hợp tốt nhất O(1) (chèn cuối, không dịch, chưa kể lần _resize hiếm gặp).

## 6. Bốn bộ dữ liệu thử
| Bộ | Dữ liệu | Kết quả mong đợi |
|---|---|---|
| Lộ trình rỗng | rỗng, insert(0, "A") | ["A"], moves = 0 |
| Chèn khi đầy | ["A","B","C","D"] (size = capacity = 4), insert(1, "X") | ["A","X","B","C","D"], moves = 3 |
| Chỉ số âm | ["A","B","C"], insert(-1, "X"); sau đó insert(-99, "Y") | ["A","B","X","C"]; rồi ["Y","A","B","X","C"] |
| Chỉ số vượt | ["A","B"], insert(99, "X") | ["A","B","X"], moves = 0 |

## 7. Cách sửa
1. Chuẩn hóa index: âm thì cộng size, nhỏ hơn -len thì bằng 0, lớn hơn len thì bằng len.
2. Nếu đầy (`_size == _capacity`) thì `_resize(2 * _capacity)` trước khi ghi.
3. Dịch phải từ cuối về: j từ size xuống index + 1.
