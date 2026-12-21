## 1. Phân tích Input / Output

### Chức năng 1: Tra điểm

- Input: Số điện thoại khách hàng.
- Xử lý:
  - Chuẩn hóa số điện thoại.
  - Kiểm tra số điện thoại có hợp lệ không.
  - Tìm số điện thoại trong dict.
- Output:
  - Nếu tồn tại: Hiển thị số điểm.
  - Nếu không tồn tại: Báo không có thành viên.
  - Nếu sai định dạng: Báo số điện thoại không hợp lệ.

### Chức năng 2: Đăng ký thành viên

- Input: Số điện thoại.
- Xử lý:
  - Chuẩn hóa và kiểm tra số điện thoại.
  - Kiểm tra số điện thoại đã tồn tại chưa.
  - Nếu chưa tồn tại thì thêm vào dict với 0 điểm.
- Output:
  - Thành công: Thông báo đăng ký và 0 điểm.
  - Trùng số: Báo số điện thoại đã là thành viên.
  - Sai số: Báo số điện thoại không hợp lệ.

### Chức năng 3: Tích điểm

- Input: Số điện thoại và số tiền hóa đơn.
- Xử lý:
  - Kiểm tra số điện thoại.
  - Kiểm tra thành viên tồn tại.
  - Kiểm tra số tiền là số nguyên và từ 1000 trở lên.
  - Tính điểm bằng số tiền chia lấy phần nguyên cho 1000.
  - Cộng điểm vào tài khoản.
- Output:
  - Thành công: Hiển thị số điểm hiện tại.
  - Sai dữ liệu: Thông báo lỗi và không thay đổi điểm.

### Chức năng 4: Đổi điểm

- Input: Số điện thoại và số điểm muốn đổi.
- Xử lý:
  - Kiểm tra số điện thoại và thành viên.
  - Kiểm tra số điểm là số nguyên dương.
  - Kiểm tra số điểm muốn đổi không lớn hơn số điểm hiện có.
  - Trừ điểm trong dict.
- Output:
  - Thành công: Hiển thị số điểm còn lại.
  - Không đủ điểm: Thông báo số điểm hiện có.
  - Dữ liệu sai: Báo lỗi và không thay đổi điểm.

### Chức năng 5: Hủy thẻ

- Input: Số điện thoại.
- Xử lý:
  - Chuẩn hóa và kiểm tra số điện thoại.
  - Kiểm tra thành viên tồn tại.
  - Xóa thành viên khỏi dict.
- Output:
  - Thành công: Thông báo đã hủy thẻ.
  - Không tồn tại: Báo không có thành viên.

### Chức năng 6: Thoát

- Input: Lựa chọn 6.
- Xử lý: Đếm số thành viên còn lại bằng len(dict).
- Output: In số thành viên và kết thúc chương trình.

---

## 2. Xử lý các trường hợp đặc biệt

### Bẫy 1: Số điện thoại có nhiều cách viết

Ví dụ:
- 0912 345 678
- 0912.345.678
- 0912345678

Cả ba được chuẩn hóa thành 0912345678.

Vì vậy, hệ thống chỉ lưu một thành viên cho số điện thoại này.

### Bẫy 2: Số điện thoại không hợp lệ

Các trường hợp:
- Chuỗi rỗng.
- 9 chữ số.
- 11 chữ số.
- Không bắt đầu bằng 0.
- Có chứa chữ cái.

Cách xử lý: Kiểm tra độ dài, chữ số và ký tự đầu tiên trước khi tra cứu.

### Bẫy 3: Số tiền và số điểm sai

- Số tiền dưới 1000: Không chấp nhận.
- Số tiền âm: Không chấp nhận.
- Số tiền thập phân: Không chấp nhận.
- Số tiền là chữ: Không chấp nhận.
- Số điểm đổi bằng 0 hoặc âm: Không chấp nhận.
- Đổi nhiều điểm hơn số hiện có: Không chấp nhận.

Các thao tác chỉ cập nhật dict sau khi toàn bộ điều kiện hợp lệ.

### Bẫy 4: Thẻ đã hủy

Sau khi hủy, số điện thoại không còn trong dict.

Nếu tiếp tục tra cứu, tích điểm hoặc đổi điểm thì hệ thống báo không có thành viên.

### Bẫy 5: Số lượng thành viên lớn

Sử dụng dict để tra cứu trực tiếp theo khóa, không duyệt toàn bộ thành viên.

---

## 3. Luồng hoạt động chương trình

1. Khởi tạo dict bằng make_members().
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Thực hiện chức năng tương ứng.
5. Nếu dữ liệu sai thì hiển thị lỗi.
6. Quay lại menu chính.
7. Nếu chọn 6 thì in số thành viên và thoát.

### Mã giả

```text
BẮT ĐẦU

members = make_members()

LẶP:
    Hiển thị menu
    Nhập lựa chọn

    NẾU lựa chọn = 1:
        Nhập số điện thoại
        Tra cứu và hiển thị điểm

    NẾU lựa chọn = 2:
        Nhập số điện thoại
        Đăng ký thành viên

    NẾU lựa chọn = 3:
        Nhập số điện thoại và số tiền
        Tính và cộng điểm

    NẾU lựa chọn = 4:
        Nhập số điện thoại và số điểm
        Kiểm tra và trừ điểm

    NẾU lựa chọn = 5:
        Nhập số điện thoại
        Hủy thẻ

    NẾU lựa chọn = 6:
        In số thành viên
        KẾT THÚC

    Nếu có lỗi:
        In thông báo lỗi

KẾT THÚC LẶP
```

---

## 4. So sánh List và Dict

### Sử dụng List

Nếu lưu thành viên trong list, khi tìm kiếm số điện thoại cần duyệt lần lượt từng phần tử.

Độ phức tạp:
- Tốt nhất: O(1), nếu tìm thấy ngay phần tử đầu.
- Trung bình: O(n).
- Xấu nhất: O(n).

Với 200.000 thành viên, trung bình cần khoảng 100.000 phép so sánh cho một lần tra cứu.

100.000 lần tra cứu cần khoảng:

100.000 x 100.000 = 10.000.000.000 phép so sánh.

### Sử dụng Dict

Dict sử dụng bảng băm (Hash Table).

Số điện thoại được sử dụng làm khóa, số điểm là giá trị.

Độ phức tạp:
- Trung bình: O(1).
- Xấu nhất: O(n), khi xảy ra nhiều va chạm băm.

Với dict, 100.000 lần tra cứu cần trung bình khoảng 100.000 thao tác tra cứu khóa, thay vì hàng tỷ phép so sánh trong trường hợp list.

### Kết luận

Dict phù hợp hơn vì tốc độ tra cứu nhanh, đặc biệt khi có hàng trăm nghìn thành viên và nhiều quầy thu ngân cùng hoạt động.

---

## 5. Vì sao cần chuẩn hóa số điện thoại?

Dict phân biệt các khóa theo giá trị chuỗi.

Ví dụ:

- "0912 345 678"
- "0912.345.678"
- "0912345678"

Nếu không chuẩn hóa, Python sẽ coi đây là ba khóa khác nhau.

Điều này có thể dẫn đến:
- Một khách hàng có nhiều thẻ thành viên.
- Không tìm được thành viên dù số điện thoại thực tế giống nhau.
- Dữ liệu bị trùng lặp.

Vì vậy, cần loại bỏ khoảng trắng và dấu chấm trước khi kiểm tra hoặc thao tác với dict.

---

## 6. Kết luận

Chương trình sử dụng dict để quản lý điểm thành viên WinMart.

Các chức năng tra cứu, đăng ký, tích điểm, đổi điểm và hủy thẻ được tách thành các hàm riêng.

Chương trình kiểm tra dữ liệu đầu vào trước khi cập nhật, giúp hạn chế lỗi và đảm bảo điểm thành viên không bị thay đổi khi thao tác thất bại.
```