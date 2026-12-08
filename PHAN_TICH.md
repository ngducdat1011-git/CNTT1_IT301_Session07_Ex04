# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lộ trình | Không cần dữ liệu; dùng list route | In các điểm theo thứ tự, ví dụ 1. Kho Quận 1 -> 2. Chợ Bến Thành | Nếu list rỗng: Lộ trình trống. |
| Chèn điểm dừng | pos: số nguyên; name: chuỗi | Đã chèn vào vị trí <i> (dịch <k> điểm). | Vị trí sai: Lỗi: Vị trí phải từ 1 đến <n+1>; tên rỗng hoặc dài hơn 40 ký tự: Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự; vị trí không phải số nguyên: Lỗi: Vị trí phải là số nguyên |
| Xóa điểm dừng | pos: số nguyên từ 1 đến n | Đã xóa <tên> (dịch <k> điểm). | Vị trí sai hoặc list rỗng: Lỗi: Vị trí phải từ 1 đến <n>; không phải số nguyên: Lỗi: Vị trí phải là số nguyên |
| Đảo ngược | Chọn 1 ở menu phụ | Đã đảo ngược (<k> lần đổi chỗ). | Lựa chọn menu phụ khác 1 hoặc 2: Lựa chọn không hợp lệ. |
| Xoay lộ trình | Chọn 2, nhập k là số nguyên từ 1 đến n | Đã xoay (<k> lần đổi chỗ). | k sai: Lỗi: Vị trí phải từ 1 đến <n>; k không phải số nguyên: Lỗi: Vị trí phải là số nguyên |
| Thoát | Chọn 5 ở menu chính | Chúc tài xế giao hàng thuận lợi! | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1.Tạo lộ trình ban đầu bằng make_route().
2.Lặp menu chính cho đến khi người dùng chọn 5.
3.Nếu chọn 1, duyệt list bằng chỉ số và in từng điểm theo thứ tự.
4.Nếu chọn 2, đọc vị trí và tên; insert_stop kiểm tra vị trí, chuẩn hóa tên, thêm một ô cuối list rồi dịch các phần tử từ cuối về vị trí cần chèn.
5.Nếu chọn 3, đọc vị trí; remove_stop kiểm tra vị trí, lưu tên bị xóa, dịch các phần tử phía sau sang trái rồi bỏ ô cuối bằng pop().
6.Nếu chọn 4, hiển thị menu phụ. Chọn 1 thì đảo toàn bộ list; chọn 2 thì đọc k và xoay bằng ba lần đảo đoạn. Lựa chọn khác in thông báo lỗi menu phụ.
7.Mỗi thao tác bắt lỗi ValueError và in Lỗi: ...; chương trình quay lại menu, không bị dừng.
8.Chọn 5 thì in lời chào và kết thúc.

Các hàm nghiệp vụ chỉ xử lý list và trả về số lần dịch/đổi chỗ; không gọi input() hoặc print().

## 3. Số điểm phải dịch

Với lộ trình có n điểm, chèn tại vị trí i phải dịch các điểm từ i đến n sang phải, nên số điểm dịch là n - i + 1. Xóa tại vị trí i phải dịch các điểm từ i+1 đến n sang trái, nên số điểm dịch là n - i.

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---:|---:|---:|---|
| Chèn | n | xấp xỉ n/2 | 0 | O(n) |
| Xóa | n - 1 | xấp xỉ n/2 | 0 | O(n) |

-Chèn ở đầu: dịch toàn bộ n điểm; chèn ở cuối: không dịch điểm nào.
-Xóa ở đầu: dịch n-1 điểm; xóa ở cuối: không dịch điểm nào.
-Trường hợp tốt nhất của thao tác dịch là O(1) (ở cuối); trường hợp xấu nhất là O(n) (ở đầu). Việc kiểm tra vị trí/tên là O(1).

## 4. Xoay bằng ba lần đảo

Ví dụ lộ trình mẫu có 5 điểm, k = 3. Mục tiêu là đưa điểm thứ 3 lên đầu, giữ thứ tự các điểm còn lại:

[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | [Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền] |
| Đảo đoạn đầu (chỉ số 0..1) | [Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền] |
| Đảo đoạn sau (chỉ số 2..4) | [Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà] |
| Đảo cả list | [Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành] |

*Vì sao đúng: Gọi list ban đầu là A + B, trong đó A là các điểm đứng trước k và B bắt đầu từ điểm k. Đảo A thành reverse(A), đảo B thành reverse(B), rồi đảo toàn bộ reverse(reverse(A) + reverse(B)). Kết quả là B + A, đúng thứ tự cần xoay.

Số lần đổi chỗ:Với n điểm và k bất kỳ, số lần đổi chỗ là:
floor((k-1)/2) + floor((n-k+1)/2) + floor(n/2).
Vì mỗi lần đảo đoạn dài m cần floor(m/2) lần đổi chỗ. Tổng thời gian là O(n).

Bộ nhớ phụ:O(1), vì chỉ dùng vài biến chỉ số và đổi chỗ trực tiếp trên list hiện có. Không tạo list mới, không dùng cắt lát. Cách cắt lát thường tạo list trung gian nên cần O(n) bộ nhớ phụ.
