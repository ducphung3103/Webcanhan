# Gộp contest Điều Kiện - Rẽ Nhánh

Yêu cầu: gộp hai contest, bỏ bài trùng, giữ nguyên phần còn lại.

- Giữ contest [725886](https://codeforces.com/gym/725886), gồm 10 bài A–J.
- Contest 725883 có 4 bài; nguồn Polygon và cấu hình từng bài trùng với A, B, C, E của 725886.
- Chỉ xóa mềm contest 725883; không sửa hay xóa bài nguồn Polygon.
- Giữ nguyên ID, chỉ số bài, tên bài, giới hạn, cấu hình và nội dung của contest 725886.
- Các bài có nguồn khác nhau được giữ nguyên. Không kết luận hai đề trùng chỉ vì cùng dạy một kiến thức.

plan.json lưu đối chiếu bài trùng. Các tệp before_*.json và source_manifests.json là bản sao cấu hình trước khi gộp. Nguồn bài được lưu bằng mã băm SHA-256 thay cho liên kết Polygon riêng tư. completed.json chỉ được tạo khi xác minh máy chủ thành công; source_verification.json đối chiếu cấu hình từng bài sau khi xóa bản dư.

Trong lúc kiểm tra, trang bài A báo không có đề tiếng Anh, cả khi thử giao diện tiếng Nga cũng không có bản tương ứng. Đây là trạng thái đã tồn tại trước thao tác gộp; thao tác gộp giữ nguyên nguồn bài.

Đợt rà tên liên quan được lưu riêng tại ../contest_name_audit_2026-10-21/: 31 contest được rà, 6 tên được sửa. Giờ thi và các cấu hình được đối chiếu với bản sao lưu gốc.
