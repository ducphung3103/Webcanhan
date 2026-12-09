# Nguồn biên soạn roadmap 5 phần

Đối chiếu ngày 21/10/2026. Hai file `CP_Knowledge_Roadmap.md` và `CP_Roadmap_Notion.md`
ở thư mục gốc dùng cùng một checklist. Mỗi mục chỉ có tên nội dung và công dụng ngắn.

## File Excel của bạn

Đã đọc sheet **Template  Contest** trong `Link Em Phung Duc Nong 15p.xlsx`, gồm
cột A–B (template/blog) và D–F (contest). Các đầu mối được dùng:

| Ô | Nội dung | Dùng trong bản mới |
| :--- | :--- | :--- |
| A6, A8 | VNOI Wiki, CSES Handbook | Chọn nhóm kiến thức và thứ tự từ cơ bản tới nâng cao. |
| A18–A20 | ncduy0303, ngthanhtrung23, chemthan | Đối chiếu các tên thuật toán cụ thể trong thư viện thi đấu. |
| A24–A31 | Centroid, Dinic, RMQ 2D, Z, MCMF, CHT, Trie | Tách thành những mục riêng theo cách dùng. |
| A32, A42–A46 | Slope Trick, Sack, Knapsack, Bitset, Dinic, tìm kiếm trên BIT | Bổ sung nhánh DP, cây và cấu trúc dữ liệu. |
| D3–D11 | Các nhóm Introductory, Sorting/Searching, DP, Graph, Math, String của CSES | Tham khảo cách gom nội dung học. |
| D30–D36 | Contest DP, Segment Tree, Graph, Matrix, KMP, RMQ | Xác định các chuyên đề có thể luyện riêng. |

Sheet **Danh sách Thuật toán** được đọc thêm để đối chiếu cách gọi các chủ đề và
các mức độ đã ghi trong workbook. Các nhãn ngắn của Excel là đầu mối tham khảo,
không được xem là nội dung đã xác minh của mọi link. Ví dụ A60 `XOR BASIS` trỏ tới
`http://tutorial/`, nên không dùng URL đó làm nguồn.

## Các nguồn công khai đã tham khảo

- [VNOI Wiki — danh mục và ý nghĩa các mức sao](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/Home.md): khung thuật toán, cấu trúc dữ liệu, đồ thị, chuỗi, toán và hình học.
- [VNOI Roadmap](https://roadmap.sh/r/vnoi-roadmap): lộ trình được trang chủ VNOI Wiki dẫn tới. Trang sơ đồ dùng giao diện động, công cụ đọc web không trích xuất được các nút; đã đối chiếu bằng danh mục có sao trên trang chủ Wiki và [bản outline trong kho Wiki](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/roadmap.md). File outline có nhãn `published: false` và một số mục chưa có bài viết, nên chỉ dùng làm tài liệu bổ sung.
- [Competitive Programmer's Handbook — kho chính thức của Antti Laaksonen](https://github.com/pllk/cphb): nền lập trình, độ phức tạp, tìm kiếm, DP, đồ thị và các chủ đề mở rộng. Đã đọc bố cục sách và các chương về nhập môn, độ phức tạp, DP, truy vấn đoạn và trò chơi.
- [ngthanhtrung23/ACM_Notebook_new — mục lục thư viện](https://ngthanhtrung23.github.io/ACM_Notebook_new/): DSU, rollback, Mo, HLD, centroid, luồng, DP optimization và các cấu trúc chuyên sâu.
- [ncduy0303/Competitive-Programming — mục lục template](https://ncduy0303.github.io/Competitive-Programming/): cách gọi và nhóm các thuật toán thường dùng.
- [chemthan/algorithm](https://github.com/chemthan/algorithm): đối chiếu các nhóm Graph, Datastructure, DP Optimization và Computational Geometry từ nguồn có trong Excel.
- [KACTL — nội dung notebook](https://github.com/kth-competitive-programming/kactl/tree/main/content): đối chiếu các nhóm toán, số học, đồ thị, hình học, chuỗi và cấu trúc dữ liệu chuyên sâu.
- [ShahjalalShohag/code-library](https://github.com/ShahjalalShohag/code-library): đối chiếu thêm nhóm thuật toán chuyên sâu và cách tổ chức thư viện theo chủ đề.

Trang CSES và PDF trên `cses.fi` đang thông báo bảo trì khi kiểm tra ngày 21/10/2026;
đã dùng kho sách chính thức trên GitHub. Nhóm bài CSES cũng đã có trong sheet Excel
và snapshot bài tập ngày 19/10/2026 của dự án. Không coi trang bảo trì là xác nhận
nội dung mới của bộ bài tập.

## Cách chia 5 phần

Phần 1 gom kiến thức toán phổ thông Việt Nam có ích cho CP theo nền tiểu học,
THCS và THPT, kèm cầu nối sang lập trình. Đây là phần chọn lọc để ôn toán, không
phải bản chép chương trình từng lớp. Lượng giác và giải tích được ghi là học theo nhu cầu.

Phần 2–5 là thứ tự học được biên soạn cho yêu cầu này. Các mốc CF 1500, 1800, 2300
và sao VNOI chỉ định hướng, không phải phép quy đổi chính thức hay cam kết rating.
Chủ đề khó vẫn có thể có bài nhập môn dễ; biết template chưa đồng nghĩa giải được
mọi bài có gắn chủ đề đó. Phần 5 mở, không phải danh mục đầy đủ mọi thuật toán tồn tại.

## Bản cũ và công cụ sinh

- [Roadmap kiến thức chi tiết cũ](roadmap_archive/CP_Knowledge_Roadmap.md) giữ bảng note và bài mẫu.
- [Roadmap 36 tuần cũ](roadmap_archive/CP_Roadmap_Notion.md) giữ lịch và danh sách bài.
- Các workbook và CSV bài tập cũ vẫn dùng hệ chuyên đề cũ.
- Sửa nội dung học ở `CP_Knowledge_Roadmap.md`, rồi chạy `python scripts/build_notion_roadmap.py`
  để chép nội dung sang bản Notion. Lệnh này giữ checkbox theo bản kiến thức;
  các chỉnh sửa chỉ có ở bản Notion sẽ bị thay bằng nội dung của bản kiến thức.
- `generate_curriculum_and_sheets.py` vẫn tạo workbook lịch học cũ; phần xuất Markdown
  dùng roadmap 5 phần mới. `build_knowledge_study.py` chỉ cập nhật bản chi tiết trong
  thư mục lưu trữ và các workbook/CSV ghi chú cũ, không thay roadmap 5 phần.
