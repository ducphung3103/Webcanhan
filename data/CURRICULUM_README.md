# Lộ trình và danh mục CP

Các file sử dụng trực tiếp ở thư mục gốc:

- `CP_Knowledge_Roadmap.md`: checklist 5 phần, từ toán phổ thông đến thuật toán chuyên sâu.
- `CP_Roadmap_Notion.md`: cùng nội dung 5 phần, dùng để import Markdown vào Notion.
- `master_curated_problems.xlsx`: danh mục, lịch tuần, nhật ký luyện tập và nguồn đối chiếu.
- `master_curated_problems.csv`: danh mục ban đầu để import thành database Notion.

Lịch 38 module/36 tuần cũ nằm ở [bản lưu trữ](roadmap_archive/CP_Roadmap_Notion.md)
và workbook. Sửa roadmap kiến thức rồi chạy `python scripts/build_notion_roadmap.py`
để xuất lại bản Notion. Lệnh xuất sẽ thay nội dung bản Notion bằng bản kiến thức.
Xem [nguồn biên soạn bản 5 phần](ROADMAP_SOURCES.md).

## Nguồn dữ liệu

`curated_problems.json` chứa bài đã chọn, phân loại theo kiến thức và ghi chú sư phạm.
`curriculum_sources.json` chứa metadata đối chiếu từ nguồn chính thức, ngày kiểm tra,
rating Codeforces và trạng thái truy cập. Hai file không chứa tiến độ cá nhân.
`scripts/curriculum.py` định nghĩa module và là nguồn duy nhất của lịch 36 tuần cũ
trong workbook. Nó không quyết định nội dung checklist 5 phần mới.

Learning Tier là thứ tự học theo kiến thức tiên quyết, không phải rating bài.
Chỉ cột Official CF Rating lấy từ API Codeforces; bài ở OJ khác để trống cột này.
Native OJ Rating là rating theo thang riêng của OJ, không quy đổi sang CF.
A2OJ là nguồn xếp bài, không được tính thành nơi chấm bài riêng.

`official_api` và `official_index` xác nhận metadata qua API/chỉ mục chính thức.
`official_page` xác nhận tên và trang đề; `indexed_official_page` dùng bản lập chỉ mục
của trang chính thức khi truy cập trực tiếp bị chặn. `unverified` là chưa đối chiếu được.
HTTP 403/timeout không được coi là bằng chứng link hỏng. Snapshot không sao chép đề bài.

## Sinh và kiểm tra

```powershell
python scripts/generate_curriculum_and_sheets.py
python -m unittest discover -s tests -v
```

Bộ sinh hoạt động offline với snapshot đã lưu. Có thể dùng
`--output-dir .tmp/preview` để xem kết quả ở thư mục riêng.
Đóng Excel trước khi ghi đè workbook đang mở.
Phần xuất Markdown dùng checklist 5 phần; workbook giữ chương trình bài tập cũ.

Khi muốn cập nhật metadata công khai:

```powershell
python scripts/refresh_curriculum_sources.py
python scripts/generate_curriculum_and_sheets.py
python -m unittest discover -s tests -v
```

Refresh ghi nhận lỗi nguồn, giữ bằng chứng lập chỉ mục đã có khi truy cập trực tiếp bị chặn,
và không tự sửa lựa chọn sư phạm. Kiểm tra `Sources` trước khi sử dụng số liệu mới.

## Ghi tiến độ

Điền `Practice_Log` trong Excel: Status, Attempt_Date, Minutes, Hints_Used,
Takeaway và Next_Review. Sinh lại workbook ở cùng đường dẫn giữ những cột này theo ID,
kể cả khi thứ tự bài thay đổi. Sao lưu nếu tự thêm cột/sheet hoặc loại bài khỏi danh mục;
bộ sinh chỉ bảo toàn các cột tiến độ được hỗ trợ cho ID vẫn còn trong danh mục.

CSV mới luôn chứa trạng thái ban đầu và không đồng bộ ngược từ Excel/Notion.
Tuần 12/24/36 dùng lại bài đã học để ôn; đổi bài cùng module nếu còn nhớ lời giải.
Một số chuyên đề nâng cao là nhánh tự chọn ngoài lịch học chính.

`Full_Master_Library` sao chép sheet Exercises từ `master_cp_data.xlsx` để tra cứu;
đây là dữ liệu gốc, chưa được rà soát như danh mục chọn lọc.
