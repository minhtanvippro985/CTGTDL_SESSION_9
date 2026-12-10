# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên:   Mã sinh viên: 

Quyết định: giữ (đúng ở mọi trường hợp biên, giữ nguyên), sửa (giữ cách làm của AI, thêm hoặc thay vài dòng), loại bỏ (bỏ cách làm của AI, viết lại).
Bằng chứng: tên và kết quả các test test_em_ đã chạy tạm với bản AI và sau khi sửa. Các test này do AI hỗ trợ tạo và đã được gỡ khỏi file test theo yêu cầu.

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|----|----|----|----|----|----|----|
| remove_all | Mã trùng liên tiếp; xóa tail | test_em_remove_all_consecutive_matches; test_em_remove_all_updates_tail | Cả 2 lỗi: chỉ xóa 1/2 mã trùng; ca xóa tail gặp AttributeError | Sửa | Không chuyển prev sau khi xóa; cập nhật tail = prev khi node cuối bị xóa | Cả 2 đạt sau sửa |
| count_with_prefix | Không có mã khớp prefix | test_em_count_with_prefix_no_matches | Đạt | Giữ | Không phát hiện lỗi trong ca đã thử | Đạt |
| oldest | Bảng tin rỗng | test_em_oldest_empty_returns_none | Lỗi AttributeError: tail là None | Sửa | Kiểm tra board.tail is None và trả None trước khi đọc .value | Đạt sau sửa |

Kết quả cuối cùng của python -m pytest -q test_ai_bang_tin.py: 4 passed in 0.03s (file test đã khôi phục nguyên bản).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Các test AI không thử mã trùng liên tiếp hoặc xóa tail trong remove_all, cũng không thử bảng tin rỗng trong oldest. Vì vậy 4 test xanh chỉ xác nhận các ca đã kiểm tra; các test test_em_ mới phát hiện được lỗi.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

* Câu lệnh:
  Đọc folder BTTH, tạo các TODO dạng điền chỗ trống hoặc viết dòng còn thiếu, rồi hướng dẫn em làm từng phần.
* Chỗ không đồng ý và bằng chứng:
  Em không đồng ý rằng 4 test AI xanh đủ chứng minh các hàm đúng. test_oldest chỉ thử bảng không rỗng; test_remove_all_two_places dùng mã trùng cách quãng và không xóa tail. Các test test_em_ tạm phát hiện 3 lỗi và đều đạt sau khi sửa; đã xóa chúng khỏi file test theo yêu cầu.


