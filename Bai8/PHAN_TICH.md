# Bài 8 – Công thức khuyến mãi hậu tố

## Input / Output và luồng

| Chức năng | Input → Output |
|---|---|
| Xem giá | In công thức và giá trước/sau của 3 sản phẩm. |
| Đổi công thức | Nhận biểu thức; chỉ lưu nếu hợp lệ và giá của mọi sản phẩm không âm. |
| Thử công thức | Chọn bộ giải, nhập biểu thức và giá → in giá khuyến mãi. |
| Đo | Đo hai bộ giải với 1.000, 2.000, 4.000 toán tử. |
| Thoát | Kết thúc; lựa chọn khác được báo không hợp lệ. |

Biểu thức trống, token lạ, số âm viết liền, thiếu/thừa toán hạng báo `Biểu thức không hợp lệ`; chia 0 báo `Không chia được cho 0`. Giá không hợp lệ hoặc giá khuyến mãi âm không làm đổi công thức cũ. Chương trình lặp menu đến khi thoát.

## Hai cách giải

**1. Rút gọn danh sách:** mỗi lượt tìm toán tử đầu tiên, tính hai số trước nó rồi thay ba phần tử bằng kết quả. Với n toán tử, thời gian O(n²), bộ nhớ O(n).

**2. Ngăn xếp:** duyệt token một lần; toán tử lấy số phải trước, số trái sau rồi đẩy kết quả. Với n toán tử (2n+1 token), thời gian O(n), bộ nhớ O(n).

Chạy tay `gia 3 + 2 * 1 - 4 /`, `gia = 1.000`: `1000 + 3 = 1003`; `1003 * 2 = 2006`; `2006 - 1 = 2005`; `2005 // 4 = 501`. Cả hai cách cho kết quả **501**. Ví dụ `5 3 - = 2`, `10 3 / = 3`.

## So sánh và kết luận

| Tiêu chí | Rút gọn danh sách | Ngăn xếp |
|---|---|---|
| Tốc độ | O(n²), chậm khi n lớn | O(n), nhanh |
| Bộ nhớ | O(n) | O(n) |
| Dễ đọc | Dễ hình dung từng bước rút gọn | Duyệt và tính rõ ràng |
| Bảo trì | Có thao tác thay/xóa chỉ số | `append`/`pop` đơn giản |
| Phù hợp | Dùng đối chiếu | Chọn cho công thức dài, kể cả 200.001 token |

Số đo mẫu của đề (ms; phụ thuộc máy):

| n | Giải pháp 1 | Giải pháp 2 |
|---:|---:|---:|
| 1.000 | 6.3 | 0.4 |
| 2.000 | 23.1 | 0.8 |
| 4.000 | 90.8 | 1.4 |

Chọn giải pháp 2 khi dùng thực tế vì chạy tuyến tính và xử lý công thức dài hiệu quả.
