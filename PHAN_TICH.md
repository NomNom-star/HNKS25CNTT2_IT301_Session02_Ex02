# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Các trường hợp sai và cách xử lý |
|---|---|---|---|
| 1. Xem kho sách | Không có dữ liệu nhập; sử dụng danh sách `books` hiện tại. | In từng đầu sách kèm số thứ tự. Cuối danh sách in `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>`. | Nếu kho rỗng, in `Kho sách đang trống.` |
| 2. Nhập sách | Nhập mã sách. Nếu mã đã có thì nhập số lượng nhập thêm. Nếu mã chưa có thì nhập tên sách, giá bán và số lượng nhập. | Mã đã có: cộng số lượng vào tồn hiện tại và in `Mã đã có: <tên> (tồn <n>).` rồi `Đã cộng thêm sách. Tồn mới: <n>.` Mã mới: thêm một dòng vào cuối kho và in `Đã thêm sách mới <mã>. Kho có <n> đầu sách.` | Số lượng nhập thêm sai: in `Lỗi: Số lượng phải là số nguyên dương`, tồn không đổi. Mã mới trống: `Lỗi: Mã sách không được để trống`; mã trùng: `Lỗi: Mã sách <MÃ> đã có trong kho`; tên trống: `Lỗi: Tên sách không được để trống`; giá sai: `Lỗi: Giá bán phải là số nguyên dương`; số lượng sai: `Lỗi: Số lượng phải là số nguyên dương`. Khi dữ liệu mới sai, kho không đổi. Số nguyên dương phải lớn hơn 0; `0`, số âm, số thập phân, chữ và chuỗi rỗng đều không hợp lệ. |
| 3. Bán sách | Nhập mã sách và số lượng bán. | Trừ số lượng bán khỏi tồn kho, in `Đã bán. <tên sách> còn <n> cuốn.` Bán đúng bằng số tồn thì tồn còn 0. | Mã không có: `Lỗi: Mã sách <MÃ> không có trong kho`. Số lượng không phải số nguyên dương: `Lỗi: Số lượng phải là số nguyên dương`. Bán nhiều hơn tồn: `Lỗi: Không đủ sách: còn <n> cuốn`. Khi thao tác lỗi, tồn kho không đổi. |
| 4. Top 3 | Không có dữ liệu nhập; sử dụng danh sách `books` hiện tại. | In tiêu đề `Top 3 sách tồn nhiều nhất:` và tối đa 3 đầu sách theo số tồn giảm dần. Nếu bằng tồn, giữ thứ tự ban đầu trong kho. | Nếu kho rỗng, in `Kho sách đang trống.` Kho gốc không bị sắp xếp lại. |
| Menu | Nhập lựa chọn từ 1 đến 5. | `1` xem kho, `2` nhập sách, `3` bán sách, `4` xem top 3, `5` thoát và in `Đã đóng sổ kho. Hẹn gặp lại!`. | Với `abc`, `7`, `2.5` hoặc Enter, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi tiếp tục hiện menu. |

Mã sách được chuẩn hóa bằng cách bỏ khoảng trắng hai đầu và đổi thành chữ in hoa. Việc tìm mã không phân biệt chữ hoa, chữ thường. Tên sách được bỏ khoảng trắng hai đầu.

## 2. Luồng chương trình

1. Gọi `make_books()` để lấy bản sao dữ liệu kho mẫu.
2. Hiện menu và nhận lựa chọn. Nếu lựa chọn không thuộc `1` đến `5`, thông báo không hợp lệ và quay lại menu.
3. Nếu chọn `1`, duyệt kho để in từng sách; đồng thời tính tổng số đầu sách, tổng số cuốn và tổng giá trị tồn.
4. Nếu chọn `2`, nhận mã và tìm sách. Nếu đã có thì chỉ nhận số lượng nhập thêm, kiểm tra số nguyên dương rồi cộng tồn. Nếu chưa có thì nhận tên, giá, số lượng; kiểm tra toàn bộ dữ liệu trước khi thêm sách mới vào cuối danh sách.
5. Nếu chọn `3`, tìm mã sách, kiểm tra số lượng bán là số nguyên dương và không vượt quá tồn. Chỉ sau khi mọi điều kiện hợp lệ mới trừ tồn.
6. Nếu chọn `4`, tạo danh sách sắp xếp riêng theo số tồn giảm dần, lấy tối đa 3 phần tử rồi in ra. Không thay đổi danh sách kho gốc.
7. Nếu chọn `5`, in lời chào kết thúc và dừng vòng lặp.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Không nên gọi `books.sort(...)` trực tiếp vì `sort()` sắp xếp ngay trên danh sách kho. Khi đó thứ tự quản lý ban đầu bị thay đổi, ảnh hưởng đến các lần xem kho hoặc xử lý tiếp theo. Bài làm dùng `sorted(books, key=lambda book: book[2], reverse=True)` để tạo một danh sách mới đã sắp xếp, sau đó lấy `[:k]`.

`sorted()` ổn định: các sách có cùng số lượng tồn vẫn giữ thứ tự tương đối như trong kho ban đầu. Danh sách mới chứa tối đa `n` tham chiếu đến các đầu sách, nên bộ nhớ phụ là **O(n)** theo số đầu sách; phần cắt lấy 3 phần tử chỉ cần tối đa 3 tham chiếu, tức **O(1)** khi `k = 3`. Các list con chứa thông tin từng sách không bị sao chép.

## 4. Big-O

Gọi `n` là số đầu sách trong kho.

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho và tổng tồn | O(n) | Duyệt `n` đầu sách để in và tính tổng số cuốn, tổng giá trị tồn. |
| 2. Nhập sách | O(n) | Cần tìm mã trong kho; trường hợp thêm sách mới còn kiểm tra mã trùng. Các thao tác cộng tồn hoặc thêm cuối danh sách có thời gian O(1) trung bình. |
| 3. Bán sách | O(n) | Tìm sách theo mã bằng duyệt tuần tự; kiểm tra và trừ tồn sau khi tìm thấy là O(1). |
| 4. Top 3 | O(n log n) | Sắp xếp danh sách mới gồm `n` đầu sách; lấy 3 phần tử đầu là O(1) với `k = 3`. |

Hàm nghiệp vụ chỉ xử lý dữ liệu và trả kết quả hoặc báo `ValueError`; việc nhập dữ liệu và in thông báo được thực hiện ở `main.py`.
