
# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng                        | Dữ liệu nhập        | Kết quả                                 |
| ---------------------------------- | ---------------------- | ----------------------------------------- |
| 1. Nhập tiền gửi và lãi suất | Tiền gửi, lãi suất | Lưu thông tin tiền gửi và lãi suất |
| 2. Số dư sau n tháng            | Số tháng (1-600)     | In số dư sau n tháng                   |
| 3. Số tháng đạt mục tiêu     | Số tiền mục tiêu   | In số tháng cần để đạt mục tiêu  |
| 4. Bảng số dư cuối năm        | Số năm (1-50)        | In số dư cuối mỗi năm                |
| 5. Thoát                          | Không có             | Kết thúc chương trình                |


- Chưa nhập dữ liệu: Chưa nhập tiền gửi và lãi suất (chức năng 1).
- Lãi suất bằng 0 hoặc số dư không tăng: Số dư không tăng, không bao giờ đạt mục tiêu.
- Quá 600 tháng: Cần hơn 600 tháng để đạt mục tiêu.
- Nhập sai dữ liệu: In Lỗi: kèm thông báo.
- Chọn sai menu: Báo lỗi và quay lại menu.

## 2. Luồng chương trình

1. Khởi tạo tiền gửi và lãi suất.
2. Hiển thị menu chính.
3. Nhập lựa chọn từ 1 đến 5.
4. Xử lý chức năng tương ứng:
   - 1: Nhập tiền gửi và lãi suất.
   - 2: Nhập số tháng, tính số dư.
   - 3: Nhập mục tiêu, tính số tháng cần thiết.
   - 4: Nhập số năm, hiển thị bảng số dư.
   - 5: Thoát chương trình.
5. Nếu nhập sai, báo lỗi và quay lại menu.
6. Lặp lại đến khi chọn thoát.

## 3. Ba hàm đệ quy

| Hàm            | Trường hợp cơ sở                               | Bước đệ quy                                                       | Vì sao dừng                                        |
| --------------- | --------------------------------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------- |
| balance_after   | Số tháng bằng 0 thì trả về số dư hiện tại | Tính lãi rồi cộng vào gốc, giảm số tháng đi 1               | Số tháng giảm dần về 0                          |
| months_to_reach | Đạt mục tiêu thì trả về số tháng           | Tính lãi, cộng vào số dư và tăng số tháng lên 1            | Đạt mục tiêu, lãi bằng 0 hoặc đủ 600 tháng |
| yearly_table    | Số năm bằng 0 thì trả về danh sách rỗng     | Tính số dư sau 12 tháng rồi gọi lại hàm với số năm giảm 1 | Số năm giảm dần về 0                            |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

**Giới hạn đệ quy tối đa 600 tháng:**

- Mỗi lần gọi đệ quy tương ứng 1 tháng.
- Đạt mục tiêu thì trả về kết quả.
- Lãi bằng 0 thì dừng vì số dư không tăng.
- Quá 600 tháng chưa đạt mục tiêu thì báo lỗi.

Giới hạn này giúp tránh vượt quá giới hạn đệ quy của Python (khoảng 1.000 tầng), hạn chế lỗi
