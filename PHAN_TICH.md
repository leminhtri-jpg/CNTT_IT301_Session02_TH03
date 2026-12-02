# Phân tích và thiết kế quầy check-in Vietjet VJ123

## 1. Input và Output

Mỗi hành khách được lưu dưới dạng `[mã đặt chỗ, họ tên, số kg hành lý]`.
Danh sách hành khách được sắp xếp tăng dần theo mã đặt chỗ.

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ |
|---|---|---|
| 1. Xem danh sách | Chọn cách xem. Nếu xem đầu hoặc cuối, nhập thêm số nguyên dương k. | In toàn bộ, k người đầu hoặc k người cuối theo đúng thứ tự. Khi xem toàn bộ, in thêm `Tổng: <n> hành khách`. Nếu k lớn hơn số người thì in tất cả. |
| 2. Check-in | Mã đặt chỗ và họ tên là chuỗi. Hành lý nhập dưới dạng chuỗi và chuyển thành số nguyên từ 0 đến 40 kg. | Chèn khách đúng vị trí rồi in `Đã check-in <mã> ở vị trí <i>/<n>.` Vị trí i đếm từ 1 và n là số khách sau khi thêm. |
| 3. Tra cứu | Chọn cách tìm và nhập chuỗi mã đặt chỗ. | In tên cách tìm, thông tin hành khách hoặc `không có <mã>`, kèm `(so sánh <s> mã).` |
| 4. Thống kê hành lý | Danh sách hành khách hiện tại. | In `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số người> hành khách.` Với 6 hành khách mẫu, tổng là 97 kg và có 2 người vượt 20 kg. |
| 5. Thoát | Nhập lựa chọn `5`. | In `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` rồi kết thúc chương trình. |

### Xử lý dữ liệu đặc biệt

| Trường hợp | Cách xử lý |
|---|---|
| Mã có khoảng trắng ở hai đầu hoặc nhập chữ thường | Bỏ khoảng trắng hai đầu và chuyển mã sang chữ hoa. Ví dụ ` cm211 ` thành `CM211`. |
| Mã sai định dạng khi check-in hoặc tra cứu | In `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`. |
| Mã đã check-in | In `Lỗi: Mã đặt chỗ <MÃ> đã check-in`. |
| Họ tên rỗng hoặc chỉ gồm khoảng trắng | In `Lỗi: Họ tên không được để trống`. |
| Hành lý sai kiểu, nhỏ hơn 0 hoặc lớn hơn 40 | In `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg`. Hai giá trị 0 và 40 đều hợp lệ. |
| Mã mới nhỏ hơn tất cả các mã hiện tại | Chèn vào đầu danh sách, trả về vị trí 1. |
| Mã mới lớn hơn tất cả các mã hiện tại | Chèn vào cuối danh sách. |
| k không phải số nguyên dương | In `Lỗi: Số hành khách phải là số nguyên dương`. |
| Chọn sai ở menu phụ | In `Lựa chọn không hợp lệ.` |
| Chọn sai ở menu chính | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Khi check-in có lỗi, danh sách hành khách giữ nguyên. Sau lỗi nhập liệu,
chương trình quay về menu chính để nhân viên tiếp tục thao tác.

## 2. Luồng chương trình

1. Gọi `make_passengers()` một lần để khởi tạo danh sách gồm 6 hành khách mẫu.
2. Hiển thị menu chính và đọc lựa chọn.
3. Nếu chọn 1, đọc cách xem. Khi xem k người đầu hoặc cuối, kiểm tra k trước khi lấy phần danh sách cần in.
4. Nếu chọn 2, đọc mã, tên và số kg. Chuẩn hóa mã, kiểm tra trùng và tìm vị trí chèn. Kiểm tra tên và số kg. Chỉ chèn khách sau khi toàn bộ dữ liệu hợp lệ.
5. Nếu chọn 3, đọc cách tìm và chuẩn hóa mã. Gọi hàm tìm tương ứng, sau đó in kết quả cùng số hành khách đã xét.
6. Nếu chọn 4, duyệt danh sách một lần để tính tổng kg và số khách vượt 20 kg.
7. Nếu chọn 5, in lời chào và kết thúc. Sau các thao tác khác, quay lại bước 2.

## 3. Số lần so sánh của hai cách tìm

Danh sách mẫu theo thứ tự là `AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609`.
Mỗi hành khách được xét tính là một bước, kể cả hành khách làm hàm dừng.

| Mã | Tìm tuần tự | Tìm có dừng sớm | Số bước tiết kiệm | Giải thích |
|---|---:|---:|---:|---|
| DN452 | 4 | 4 | 0 | Cả hai cách đều gặp đúng mã ở người thứ 4. |
| CA000 | 6 | 3 | 3 | Cách dừng sớm xét AB123, BK207 rồi CK310. Vì CK310 lớn hơn CA000 nên dừng ở người thứ 3. |
| AA000 | 6 | 1 | 5 | Mã đầu tiên AB123 đã lớn hơn AA000. |
| ZZ999 | 6 | 6 | 0 | Cả 6 mã đều nhỏ hơn ZZ999 nên phải xét hết danh sách. |

Dừng sớm có lợi khi mã cần tìm vắng mặt và ta gặp một mã lớn hơn trước
cuối danh sách. Vì danh sách tăng dần, mọi mã phía sau cũng lớn hơn mã cần tìm.

Nếu tìm thấy mã, cả hai cách đều xét đến cùng một vị trí. Nếu mã cần tìm
lớn hơn mọi mã trong danh sách, cả hai đều xét đủ n người. Vì vậy, thời gian
xấu nhất của cả hai cách là O(n).

## 4. Chi phí check-in và bộ nhớ phụ của thống kê

Gọi n là số hành khách trước khi chèn. Tìm vị trí chèn có thể phải xét đến n
hành khách. Nếu chèn vào chỉ số i, tính từ 0, list Python phải dịch n - i phần tử
sang phải. Chèn đầu phải dịch n phần tử. Chèn cuối không phải dịch phần tử nào
nhưng phải duyệt qua cả danh sách để xác định vị trí. Thời gian check-in trong
trường hợp xấu nhất là O(n).

Chức năng thống kê duyệt mỗi hành khách đúng một lần. Hàm cộng số kg vào
biến tổng và tăng biến đếm khi số kg lớn hơn 20. Người mang đúng 20 kg vẫn
được tính vào tổng kg và không thuộc nhóm vượt giới hạn.

Số biến dùng thêm cố định dù danh sách dài bao nhiêu. Vì vậy, chức năng
thống kê có thời gian O(n) và bộ nhớ phụ O(1).