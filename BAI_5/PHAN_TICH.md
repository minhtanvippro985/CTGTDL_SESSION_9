# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Input | Output hợp lệ | Trường hợp sai |
|---|---|---|---|
| Xem mới nhất | k là số nguyên dương | In tối đa k tin; bảng rỗng in không tin | Lỗi: Số thông báo phải là số nguyên dương |
| Thêm tin | Nội dung sau khi bỏ khoảng trắng dài 1–60 ký tự | Thêm ở đầu; in số tin hiện có | Lỗi: Thông báo phải có từ 1 đến 60 ký tự |
| Xem theo thứ tự | i từ 1 đến size | In tin thứ i, tính từ mới nhất | Lỗi: Thứ tự phải từ 1 đến <size> |
| Đo so sánh | Chọn chức năng 4 | In thời gian thêm đầu và đọc vị trí của list/danh sách liên kết | Không có input dữ liệu |
| Thoát / menu | Chọn 5 hoặc lựa chọn khác | 5: in lời chào và dừng | Lựa chọn sai: in thông báo không hợp lệ |

## 2. Luồng chương trình

Tạo bảng mẫu, lặp menu đến khi chọn 5. Chức năng 1 gọi latest; 2 gọi push; 3 gọi notice_at; 4 gọi hai hàm đo. Bắt ValueError ở dữ liệu người dùng để báo lỗi mà không dừng chương trình.

## 3. Big-O

| Thao tác | List | Danh sách liên kết | Lý do |
|---|---:|---:|---|
| Thêm vào đầu | O(n) | O(1) | List phải dời các phần tử; danh sách liên kết chỉ đổi head. |
| Đọc vị trí i | O(1) | O(n) | List truy cập theo chỉ số; danh sách liên kết phải đi qua các node. |

## 4. Số đo trên máy

Python 3.15.2, Windows 10 64-bit. Thời gian thay đổi theo tải máy.

| Phép đo | n | List (ms) | Danh sách liên kết (ms) |
|---|---:|---:|---:|
| Thêm đầu | 10,000 | 15.413 | 2.912 |
| Thêm đầu | 20,000 | 59.899 | 4.880 |
| Thêm đầu | 40,000 | 289.705 | 8.729 |
| Đọc vị trí | 2,000 | 0.010 | 2.781 |
| Đọc vị trí | 4,000 | 0.006 | 5.440 |
| Đọc vị trí | 8,000 | 0.007 | 11.131 |

Khi n tăng gấp đôi, thời gian thêm của list tăng khoảng 3.9–4.8 lần; của danh sách liên kết tăng 1.7–1.8 lần. Đọc vị trí trên danh sách liên kết tăng khoảng 2 lần; thời gian list quá nhỏ nên số đo bị nhiễu và không thể so tỷ lệ đáng tin cậy.

## 5. Kết luận

Nên dùng danh sách liên kết khi thường xuyên thêm tin mới ở đầu. Nếu thường xuyên xem tin theo vị trí tùy ý, list phù hợp hơn vì truy cập chỉ số O(1). Chạy `kiem_tra.py` từ thư mục `BAI_5` thì đạt 6/6. Nếu chạy bằng đường dẫn tuyệt đối khi PowerShell đang ở thư mục gốc, `run_cli()` tìm `main.py` theo thư mục hiện tại thay vì thư mục chứa `kiem_tra.py`, nên mục CLI không thấy đúng output và chỉ đạt 5/6.
