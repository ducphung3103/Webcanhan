# Bổ sung bài cho tab thử thách

Đã cập nhật [Thử thách - Giấu tag](https://docs.google.com/spreadsheets/d/1YFx9kPEHf_OJk3snWNTh-OHWhbZpWEXorI7rlCzEm_o/edit#gid=1883396471)
ngày 21/10/2026: thêm 300 bài, từ 113 lên 413 bài.

- Đọc lại 17 tab hiện tại, bao gồm các mã CF dạng văn bản chưa gắn hyperlink.
  Tìm thêm được 1 bài khó chưa có trong tab thử thách.
- 292 bài CF mới đều có rating chính thức từ 2300, được xác nhận trong snapshot
  API của phiên này. Các bài lấy từ kho CF được chọn theo nhiều khoảng rating,
  kết hợp bài phổ biến và bài mới hơn, bỏ special problem và bài chưa có rating.
- 8 bài khác lấy từ IOI/APIO/JOI/DMOPC. Độ khó là nhận định định tính hoặc mức
  Hard/Very Hard trong tài liệu, không quy đổi sang rating Codeforces.
- 91 bài mới có tag DSU chính thức. Rà soát 41 bài từng gợi ý trong TODOLIST:
  31 bài đạt 2300+ đã có sẵn; 10 bài dưới 2300 không đưa vào tab thử thách.
- Không lặp URL chuẩn hóa hoặc cùng tên bài CF giữa đợt mới và đợt cũ.
  Các phiên bản Easy/Hard có tên và giới hạn khác nhau vẫn là các bài riêng.
- Trộn riêng 300 bài mới, giữ thứ tự và mã của 113 bài trước đó. Đọc tiến độ
  live ngay trước khi ghi; không sao chép trạng thái từ bản snapshot cũ.
- Chỉ thêm dòng mới và mở rộng bộ lọc/checkbox/định dạng; ô cũ duy nhất được
  cập nhật là B3, để bộ đếm tiến độ phản ánh tổng số bài mới.

Sau cập nhật đã kiểm tra toàn bộ link, mã, checkbox, cột để trống và công thức
tiến độ. 10.693 ô cũ đối chiếu không thay đổi; nhận xét, solution và tiến độ
trên các tab gốc giữ nguyên. Báo cáo trong `published.json`.

Nguồn:

- [Codeforces API](https://codeforces.com/api/problemset.problems): bài, tag,
  rating và thống kê giải; dữ liệu đầy đủ lưu trong `codeforces_snapshot.json`.
- [Errichto: Square Root Techniques](https://codeforces.com/blog/entry/96713).
- [box: Square root decomposition and applications](https://codeforces.com/blog/entry/83248).
- [USACO Guide: Offline Deletion](https://usaco.guide/adv/offline-del).
- [USACO Guide: Square Root Decomposition](https://usaco.guide/plat/sqrt).
- [CP-Algorithms: Offline deletion](https://cp-algorithms.com/data_structures/deleting_in_log_n.html).
- Trang đề gốc trên oj.uz/DMOJ được ghi kèm mỗi bài trong `plan.json`.

`plan.json` có tên thật, tag, rating, nguồn và lý do chọn để kiểm toán, nên
không mở trong lúc luyện nếu muốn tránh gợi ý. Tab thử thách không chứa những
trường này trong cột ẩn hay note. Các tệp JSON trước/sau và yêu cầu gửi lên
giúp đối chiếu nếu cần; không tự chạy lại một lần ghi bị timeout.
