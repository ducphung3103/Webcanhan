# Bảng note và bài mẫu của roadmap chi tiết cũ

[Bản chi tiết được lưu tại đây](roadmap_archive/CP_Knowledge_Roadmap.md), gồm
95 chuyên đề nhỏ, mỗi chuyên đề 3 bài mẫu và một bảng note. Roadmap đang dùng
ở thư mục gốc đã chuyển sang checklist 5 phần; bộ sinh bên dưới chỉ xử lý bản cũ.
Các chuyên đề rộng chỉ lấy ba hướng áp dụng tiêu biểu. Cột Vai trò phân biệt bài trực tiếp,
bài bước đệm và bài thuộc một nhánh; không mặc định ba bài bao phủ toàn bộ kiến thức.

## Ghi chép

- Trong Markdown: sửa Trạng thái/Ghi chú của từng bài, điền bảng **Ghi chú khi học**.
- Trong `CP_Learning_Notes.xlsx`: ghi kiến thức ở `Topic_Notes`, tiến độ ở `Practice_Log`.
- Trong Notion: import `CP_Topic_Notes.csv` và `CP_Sample_Problems.csv`; dùng Topic_ID
  để nối chuyên đề với các lượt bài. Chuyển cột trạng thái sang Select và ngày sang Date.

Một bài có thể xuất hiện trong nhiều chuyên đề, với mục tiêu khác nhau. Tiến độ từng lượt
được giữ theo Assignment_ID = Topic_ID / Problem_ID. Có 285 lượt và 243 bài khác nhau.
Không tạo rating giả cho các OJ không có rating Codeforces.

## Sinh lại offline

```powershell
python scripts/build_knowledge_study.py
```

Danh mục đã ghép bài nằm trong `data/knowledge_study_plan.json`; metadata nguồn nằm
trong `data/study_problem_sources.json`. Metadata Luogu đối chiếu trang chính thức,
gồm cả tiêu đề gốc và tên hiển thị tiếng Anh, ở `data/study_extra_sources.json`.

Bộ sinh giữ các ô Trạng thái/Ghi chú trong bảng bài Markdown và nguyên bảng note
giữa marker `note:<Topic_ID>`. Excel giữ các cột note/tiến độ được hỗ trợ theo ID.
Không đổi tên header/ID/marker nếu muốn dùng chức năng này. Những thay đổi vào
phần link bài hoặc mô tả kỹ thuật sẽ được cập nhật lại từ danh mục khi sinh.

Sao lưu workbook nếu tự thêm cột/sheet hoặc loại chuyên đề/bài khỏi danh mục.
Đóng Excel trước khi sinh lại file đang mở. Có thể xuất thử ra thư mục khác:

```powershell
python scripts/build_knowledge_study.py --output-dir .tmp/study-preview
```

Markdown, Excel và Notion không tự đồng bộ tiến độ với nhau. CSV phản ánh workbook
tại lúc chạy bộ sinh; muốn nhập bản cập nhật vào Notion, cần tự ghép theo ID và giữ ghi chú cũ.

## Cập nhật nguồn và kiểm tra

```powershell
python scripts/refresh_study_sources.py
python scripts/build_knowledge_study.py
python -m unittest discover -s tests -v
```

Refresh đọc API Codeforces, chỉ mục CSES và kho Library Checker công khai. Library Checker
đối chiếu slug và title trong kho bài chính thức; việc chọn kỹ thuật luyện là quyết định
sư phạm ghi trong focus, không suy ra máy móc từ tags. Công cụ refresh dùng Python 3.11+.
