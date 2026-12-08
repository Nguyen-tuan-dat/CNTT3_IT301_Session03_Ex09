# Phân tích và thiết kế: tra cứu giao dịch theo mã

## 1. Input / Output
| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `find_transaction` | `codes`: list[str]; `target`: str; `index`: int | Vị trí `int` (đánh số từ 0) của kết quả đầu tiên tính từ `index` | Chuẩn hóa cả mã trong list và mã tìm kiếm; mã trùng vẫn trả vị trí đầu tiên; list rỗng hoặc không tìm thấy trả `-1`; `index` âm được đưa về 0 |
| `count_matches` | `codes`: list[str]; `target`: str; `index`: int | Số lượng `int` mã khớp từ `index` | Chuẩn hóa trước khi so sánh; mã trùng được đếm đủ; list rỗng hoặc không có kết quả trả `0`; `index` âm được đưa về 0 |
| `search_message` | `codes`: list[str]; `target`: str | Chuỗi `str` thông báo dòng tìm thấy | Mã trống sau chuẩn hóa: `Mã giao dịch trống, vui lòng nhập lại.`; không có mã: `Không tìm thấy giao dịch <MÃ>.`; có nhiều mã: thông báo dòng đầu tiên và số lần xuất hiện; list rỗng: thông báo không tìm thấy |

## 2. Ba câu hỏi kiểm tra
| Câu hỏi | find_transaction | count_matches |
|---|---|---|
| Cơ sở | `index >= len(codes)`: đã duyệt hết mà không thấy, trả `-1`. | `index >= len(codes)`: không còn phần tử, trả `0`. |
| Phần ghép | Nếu phần tử hiện tại khớp thì trả `index`; nếu không, dùng kết quả lời gọi ở `index + 1`. | Cộng `1` nếu phần tử hiện tại khớp (ngược lại cộng `0`) với số lượng tìm được ở phần còn lại. |
| Tiến về cơ sở | Mỗi lời gọi tăng `index` thêm 1, nên khoảng cách đến `len(codes)` giảm dần. | Mỗi lời gọi cũng tăng `index` thêm 1, đến khi `index == len(codes)` thì dừng. |


## 3. Cắt list và truyền vị trí
| Cách | Số phần tử bị sao chép với n giao dịch |
|---|---:|
| `codes[1:]` ở mỗi mức đệ quy | `(n-1) + (n-2) + ... + 1 + 0 = n(n-1)/2`, tức `O(n²)` phần tử được sao chép tổng cộng. |
| Truyền `index` | `0`; mỗi lời gọi chỉ truyền tham chiếu list ban đầu và một số nguyên vị trí, không tạo list con. |


## 4. Chạy tay `find_transaction(["A", "B", "C"], "C")`
| Lời gọi | Kiểm tra | Kết quả khi quay lên |
|---|---|---|
| `find_transaction(codes, "C", 0)` | `A != C`, gọi tiếp với index 1 | Nhận kết quả từ index 1 là 2, trả 2 |
| `find_transaction(codes, "C", 1)` | `B != C`, gọi tiếp với index 2 | Nhận kết quả từ index 2 là 2, trả 2 |
| `find_transaction(codes, "C", 2)` | `C == C` | Trả 2 ngay, không gọi sâu hơn |

Vậy kết quả cuối cùng là `2` (vị trí bắt đầu từ 0).

## 5. Call stack khi tìm ở dòng 600; trường hợp 5.000 giao dịch
Khi mã cần tìm ở dòng 600 (index 599), `find_transaction` tạo các lời gọi với index từ 0 đến 599. Tại độ sâu lớn nhất, stack có khoảng 600 khung lời gọi của hàm này; sau khi gặp mã, các khung trước đó lần lượt nhận kết quả và trả về.

Minh họa rút gọn tại lúc sâu nhất:

```text
find_transaction(index=0)
  find_transaction(index=1)
    find_transaction(index=2)
      ...
        find_transaction(index=597)
          find_transaction(index=598)
            find_transaction(index=599)  # tìm thấy, trả 599
```

Với 5.000 giao dịch, độ sâu có thể lên đến khoảng 5.000 lời gọi. Python thường giới hạn độ sâu đệ quy mặc định khoảng 1.000, nên có thể phát sinh `RecursionError` trước khi tìm đến cuối danh sách. Đề xuất: nếu nghiệp vụ thực tế cho phép, dùng vòng lặp để duyệt danh sách dài; hoặc thiết kế xử lý theo từng lô/đặt giới hạn số giao dịch. Không nên tùy tiện tăng recursion limit vì có thể làm cạn call stack. Trong phạm vi bài này vẫn phải giữ cách đệ quy theo yêu cầu; bộ kiểm tra 600 phần tử nằm trong giới hạn thông thường.

## 6. Độ phức tạp
Gọi n là số phần tử cần xét từ `index` đến cuối list.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `find_transaction` | Tốt nhất `O(1)` nếu khớp ngay; xấu nhất `O(n)` nếu ở cuối hoặc không có | `O(n)` do tối đa n khung call stack; không tạo list phụ |
| `count_matches` | `O(n)` vì phải xét tất cả phần tử | `O(n)` do call stack; không tạo list phụ |
| `search_message` | Tối đa `O(n) + O(n) = O(n)` khi tìm thấy, gồm một lượt tìm vị trí và một lượt đếm; nếu không tìm thấy chỉ cần lượt tìm | `O(n)` do các lời gọi đệ quy bên trong; hai lượt chạy tuần tự, không đồng thời |

Khi `search_message` tìm thấy mã, tổng số lời gọi đệ quy trong trường hợp xấu nhất là `(n + 1) + (n + 1) = 2n + 2`: mỗi hàm có tối đa n lời gọi xử lý phần tử và một lời gọi chạm trường hợp cơ sở. Nếu không tìm thấy, chỉ `find_transaction` chạy đệ quy, tối đa `n + 1` lời gọi. `normalize` và việc tạo chuỗi thông báo không làm thay đổi bậc Big-O theo số giao dịch.

## 7. Bộ dữ liệu thử và kết quả
Dữ liệu chuẩn dùng trong các trường hợp chính:
```python
codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
```

| STT | Đầu vào / thao tác | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---:|---|---|---|
| 1 | `search_message(codes, "MM2403")` | `Tìm thấy MM2403 ở dòng 3.` | `Tìm thấy MM2403 ở dòng 3.` |
| 2 | `search_message(codes, "mm2405 ")` | `Tìm thấy MM2405 ở dòng 5.` | `Tìm thấy MM2405 ở dòng 5.` |
| 3 | `search_message(codes, "MM2402")` | `Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).` | `Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).` |
| 4 | `search_message(codes, "MM9999")` | `Không tìm thấy giao dịch MM9999.` | `Không tìm thấy giao dịch MM9999.` |
| 5 | `search_message([], "MM2401")` | `Không tìm thấy giao dịch MM2401.` | `Không tìm thấy giao dịch MM2401.` |
| 6 | `search_message(codes, "   ")` | `Mã giao dịch trống, vui lòng nhập lại.` | `Mã giao dịch trống, vui lòng nhập lại.` |
| 7 | `find_transaction(["A", "B", "C"], "C")` | `2` | `2` |
| 8 | `count_matches(codes, "MM2402")` | `2` | `2` |
| 9 | Tìm cuối list gồm 600 mã `MM00000` đến `MM00599` | `find_transaction(..., "MM00599") == 599` | `599` |

Năm bẫy được phủ: chuẩn hóa chữ thường/khoảng trắng, mã trùng, list rỗng, mã tìm kiếm trống và list dài 600 phần tử.

## 8. Cách chạy
Mở terminal tại thư mục chứa các tệp và chạy:
```bash
python tim_giao_dich.py
python kiem_tra.py
```
Kết quả kiểm tra mong đợi: `5/5 mục đạt`.