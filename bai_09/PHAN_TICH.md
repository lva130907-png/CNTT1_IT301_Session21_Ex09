
# Phân tích và thiết kế: tra cứu hàng loạt mã vận đơn

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_strictly_sorted` | `codes` (list) | `True` nếu tăng ngặt | `False` nếu sai thứ tự hoặc trùng mã |
| `find_code` | `codes` (list), `code` (str) | `(vị trí, số bước)` | `(None, số bước)` nếu không tìm thấy, `(None, 0)` nếu list rỗng |
| `lookup_report` | `codes` (list), `queries` (list) | List báo cáo từng lượt và dòng tổng | List sai thứ tự trả thông báo, mã rỗng bỏ qua |

## 2. Giải thuật find_code và lưu đồ

- B1: Khởi tạo `left = 0`, `right = len(codes) - 1`, `steps = 0`
- B2: Khi `left <= right`, tính `mid = (left + right) // 2`
- B3: Tăng `steps` mỗi lần xét `codes[mid]`
- B4: Nếu tìm thấy mã, trả vị trí và số bước
- B5: Nếu mã giữa nhỏ hơn mã cần tìm, tìm nửa bên phải
- B6: Nếu mã giữa lớn hơn mã cần tìm, tìm nửa bên trái
- B7: Hết phạm vi tìm kiếm thì trả `(None, steps)`

```text
Bắt đầu
   |
Khởi tạo left, right, steps
   |
left <= right?
  | Không       | Có
  v             v
Trả None     Tính mid, tăng steps
                |
          codes[mid] == code?
             | Có       | Không
             v          v
        Trả vị trí   codes[mid] < code?
                     | Có       | Không
                     v          v
                 left=mid+1  right=mid-1
                     |          |
                     +---- Quay lại
```

## 3. Chạy tay tra GH10230

| Lần | left | right | mid | Mã được xét |
|---|---:|---:|---:|---|
| 1 | 0 | 7 | 3 | GH10088 |
| 2 | 4 | 7 | 5 | GH10160 |
| 3 | 6 | 7 | 6 | GH10194 |
| 4 | 7 | 7 | 7 | GH10230 |

Kết quả: `(7, 4)`

## 4. Kiểm tra thứ tự một lần hay từng lượt

- Kiểm tra một lần khi nạp: O(n)
- Kiểm tra mỗi lượt: O(n × q)
- Kiểm tra một lần tiết kiệm thời gian khi có nhiều lượt tra

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Tra `GH10088` | Vị trí 3, 1 bước | Vị trí 3, 1 bước |
| Tra ` gh10021 ` | Vị trí 0, 3 bước | Vị trí 0, 3 bước |
| Tra `GH10100` | Không có, 3 bước | Không có, 3 bước |
| List đảo thứ tự hoặc trùng mã | Thông báo danh sách chưa xếp | Đúng thông báo |
| List rỗng, tra `GH10021` | Không có, 0 bước | Không có, 0 bước |
| Truy vấn rỗng | Bỏ qua, không tính lượt | Bỏ qua, không tính lượt |
| List 100.000 mã, 10.000 lượt | Mỗi lượt không quá 17 bước | Đạt kiểm thử |

## 6. Độ phức tạp

- `is_strictly_sorted`: O(n)
- `find_code`: O(log n)
- `lookup_report`: O(n + q log n)

Với 100.000 mã và 10.000 lượt tra:

- Tìm kiếm nhị phân: tối đa khoảng 170.000 bước
- Tìm kiếm tuần tự: khoảng 650 triệu bước
