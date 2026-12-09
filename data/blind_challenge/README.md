# Tab thử thách giấu tag

Đã tạo ngày 21/10/2026: [Thử thách - Giấu tag](https://docs.google.com/spreadsheets/d/1YFx9kPEHf_OJk3snWNTh-OHWhbZpWEXorI7rlCzEm_o/edit#gid=1883396471).

**Hiện có 413 bài.** Đợt bổ sung ngày 21/10 đã thêm 300 bài vào cuối danh sách,
gồm 292 bài Codeforces từ 2300 và 8 bài olympiad/DMOPC nâng cao. Trong số bài
mới có 91 bài mang tag DSU chính thức. Đợt mới cũng bổ sung bài từ các danh mục
rollback/chia căn, rồi cân bằng các nhóm kỹ thuật khác trước khi xáo trộn.
Mã BT-001–BT-113 và nhật ký cũ được giữ nguyên; bài mới là BT-114–BT-413.
Đã đối chiếu 10.693 ô cũ, chỉ cập nhật công thức tiến độ B3; không phát hiện sai khác.
Chi tiết và nguồn nghiên cứu: [đợt mở rộng](expansion_2026-10-21/README.md).

Phần dưới mô tả đợt tạo ban đầu với 113 bài.

Đọc trực tiếp 16 tab hiện có, thu được 629 link bài duy nhất, bao gồm các link
mới ở tab gốc chưa có trong 9 tab phân loại. Chọn 113 bài, không lấy bài ngoài
Google Sheet: 77 bài Codeforces có rating chính thức từ 2300, 36 bài ở nguồn
khác theo nhãn Hard/4+ hoặc mức học 4–5 hiện có. Bỏ một số bài nhập môn làm
bước đệm trong chương nâng cao. Mức học và nhãn khó ở nguồn khác là đánh giá
định tính, không phải rating quy đổi sang Codeforces. Bài thiếu căn cứ về độ
khó không được chọn. Bài đã làm vẫn có thể dùng để tự giải lại.

Rating được đọc từ https://codeforces.com/api/problemset.problems trong phiên
chuẩn bị này. Trộn toàn bộ danh sách bằng SystemRandom, sau đó lưu cố định thứ
tự để tiến độ luyện không thay đổi khi mở lại.

Tab mới chỉ chứa mã trung tính, link đề với nhãn Mở đề, checkbox AC, thời gian,
số lần nộp và nhật ký để trống. Không gửi tên bài, chủ đề, rating, gợi ý,
solution vào cột ẩn, note hay metadata của tab thử thách. Các trang chấm bài
bên ngoài có thể có tag riêng; tab Google Sheet không điều khiển giao diện OJ.

Sau khi ghi đã đối chiếu 113 link, mã bài, checkbox và công thức tiến độ;
10.345 ô có nội dung/ghi chú của các tab trước đó không thay đổi. Kết quả ở
`published.json`. Công cụ từ chối ghi đè nếu tab đã tồn tại để bảo vệ nhật ký luyện.

`selection_audit.json` chứa tên thật và tiêu chí lựa chọn để kiểm toán;
không mở tệp này trong lúc luyện nếu muốn tránh gợi ý. Các tệp JSON còn lại
lưu bản chụp trước/sau và yêu cầu cập nhật để đối chiếu khi cần.
