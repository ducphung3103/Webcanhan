# Rà và sửa tên contest lần hai

Đọc trực tiếp cả hai ô tên English/Russian của toàn bộ 30 contest đang tồn tại có quyền sửa; bỏ qua 4 contest đã xóa. Danh sách Mashups không có trang tiếp theo.

Phát hiện 3 tên phụ bị mất dấu & trong mã HTML, nên giải mã HTML thông thường không phát hiện được:

| Contest | Trước | Sau |
| --- | --- | --- |
| [638465](https://codeforces.com/gym/638465) | Đồng Thaacute;p | Đồng Tháp |
| [638243](https://codeforces.com/gym/638243) | Học trograve; con rugrave;a | Học trò con rùa |
| [581110](https://codeforces.com/gym/581110) | bảng khocirc;ng chuyecirc;n | bảng không chuyên |

Chỉ sửa ô russianName ở ba contest trên. Giữ nguyên tên chính, danh sách bài và mọi cấu hình khác.

- live_names.json: hai ô tên của 30 contest trước khi sửa.
- plan.json: ba thay đổi đã xác định.
- before_*.json và after_*.json: toàn bộ cấu hình và danh sách bài trước/sau mỗi lần lưu.
- completed.json: chỉ được tạo khi mọi thay đổi được xác minh trên máy chủ.
- final_live_names.json: đợt rà cuối của toàn bộ 30 contest, gồm cả phát hiện mã HTML bị mất dấu &.
