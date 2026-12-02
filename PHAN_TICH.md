# Phân tích và thiết kế: Sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem toàn bộ sổ quỹ | Lựa chọn menu (chuỗi) | Danh sách giao dịch, loại thu/chi, số tiền và số dư sau mỗi giao dịch | Sổ quỹ chưa có giao dịch |
| 1. Xem giao dịch gần nhất | Số lượng giao dịch cần xem (chuỗi, chuyển thành số nguyên dương) | In ra k giao dịch gần nhất, giao dịch mới nhất trước | Lỗi: Số giao dịch phải là số nguyên dương |
| 2. Ghi giao dịch | Loại giao dịch (chuỗi THU/CHI), số tiền (chuỗi số nguyên dương) | Thông báo ghi giao dịch thành công, mã giao dịch mới và số dư hiện tại | Lỗi: Loại giao dịch phải là THU hoặc CHI; Số tiền phải là số nguyên dương; Không đủ tiền trong quỹ |
| 3. Báo cáo tổng thu, tổng chi | Lựa chọn menu (chuỗi) | Tổng thu, tổng chi và số dư cuối | Lựa chọn không hợp lệ |
| 3. Top 3 khoản chi | Lựa chọn menu (chuỗi) | Danh sách tối đa 3 khoản chi lớn nhất, từ lớn đến nhỏ | Chưa có khoản chi nào |
| 4. Đo hiệu năng | Không cần nhập | Bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000 | Không có dữ liệu nhập |
| Menu chính, menu phụ | Lựa chọn chức năng (chuỗi) | Chuyển đến chức năng tương ứng | Lựa chọn không hợp lệ |

## 2. Luồng chương trình

1. Chương trình gọi hàm `make_book()` để tạo bản sao sổ quỹ mẫu.
2. Hiển thị menu chính gồm 5 chức năng.
3. Người dùng nhập lựa chọn:
   - **Chức năng 1:** Gọi `view_menu()` để xem toàn bộ sổ quỹ hoặc xem k giao dịch gần nhất.
   - **Chức năng 2:** Gọi `add_menu()` để nhập loại giao dịch và số tiền. Chương trình kiểm tra dữ liệu, tạo mã giao dịch mới và thêm giao dịch vào cuối sổ.
   - **Chức năng 3:** Gọi `report_menu()` để xem tổng thu, tổng chi, số dư cuối hoặc top 3 khoản chi lớn nhất.
   - **Chức năng 4:** Gọi `benchmark_menu()` để đo thời gian tính số dư và dung lượng bộ nhớ của sổ quỹ.
   - **Chức năng 5:** Thoát chương trình.
4. Nếu lựa chọn không hợp lệ, chương trình thông báo lỗi và hiển thị lại menu.
5. Các giao dịch mới được lưu trong danh sách `book` cho đến khi chương trình kết thúc.

## 3. Hai cách tính số dư từng dòng

Giả sử sổ quỹ có n giao dịch.

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---:|---|---:|
| Cộng lại từ đầu cho mỗi dòng | 1 + 2 + ... + n = n(n+1)/2 | O(n²) | 800.020.000 lượt duyệt giao dịch |
| Một lượt duyệt | n | O(n) | 40.000 lượt duyệt giao dịch |

**Giải thích:**

- **Cộng lại từ đầu:** Khi tính số dư sau mỗi giao dịch, chương trình phải tính lại từ giao dịch đầu tiên đến giao dịch hiện tại. Vì vậy, số lần xử lý tăng nhanh khi số lượng giao dịch tăng.
- **Một lượt duyệt:** Chương trình sử dụng biến `current_balance` để lưu số dư hiện tại. Mỗi giao dịch chỉ cần cộng tiền thu hoặc trừ tiền chi một lần rồi lưu kết quả vào danh sách.

**Kết luận:** Cách một lượt duyệt hiệu quả hơn vì có độ phức tạp O(n), trong khi cách cộng lại từ đầu có độ phức tạp O(n²).

## 4. Số đo trên máy của bạn

**Thông tin môi trường:**

- Phiên bản Python: Python 3.14.5
- Hệ điều hành: Windows
- Công cụ chạy: Git Bash
- Hàm đo thời gian: `timeit.timeit()`
- Hàm đo bộ nhớ: `sys.getsizeof()`

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---:|---:|---:|
| 20.000 | 3.4745 | 173.016 |
| 40.000 | 1.7814 | 351.064 |
| 80.000 | 2.8347 | 711.960 |

**Nhận xét:**

- Kích thước list sổ tăng theo số lượng giao dịch. Khi số giao dịch tăng từ 20.000 lên 40.000 rồi 80.000, dung lượng list cũng tăng tương ứng.
- Thời gian tính số dư không tăng đều theo số lượng giao dịch. Cụ thể, 40.000 giao dịch có thời gian đo được thấp hơn 20.000 giao dịch.
- Nguyên nhân là thời gian chạy rất ngắn, có thể bị ảnh hưởng bởi các yếu tố như tải hệ thống, tiến trình nền và sai số đo.
- Hàm `balance()` chỉ duyệt danh sách một lần nên có độ phức tạp O(n).
- `sys.getsizeof(book)` chỉ đo dung lượng của list bên ngoài, chưa tính dung lượng các list giao dịch con và các phần tử bên trong.

**Kết luận:** Kết quả đo bộ nhớ cho thấy dung lượng list tăng gần tuyến tính theo số lượng giao dịch. Thời gian đo có dao động nhưng thuật toán tính số dư vẫn có độ phức tạp O(n) theo phân tích code.