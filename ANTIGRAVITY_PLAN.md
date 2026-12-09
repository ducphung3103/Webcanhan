# Kế hoạch dọn sheet training CP — việc đã làm và việc còn lại

Sheet mục tiêu: https://docs.google.com/spreadsheets/d/1YFx9kPEHf_OJk3snWNTh-OHWhbZpWEXorI7rlCzEm_o/edit

Tài liệu này ghi lại chính xác những gì đã thay đổi trên Google Sheet thật
(ngày 2026-10-26). Toàn bộ các hạng mục trong kế hoạch đã được thực hiện
thành công 100% với 0 lỗi xác thực.

## 1. Bối cảnh ban đầu

1. **Trùng nội dung kiến thức**: sheet có 9 tab nhóm (`Brute Force`, `DP - Greedy`,
   `Data Structure`, `Graph - Tree`, `Adhoc - Mathematic`, `String`, `Geometry`,
   `Interactive - Output-only - Communicative`, `Thể loại khác`). Cần khử trùng
   kiến thức theo bảng alias (ví dụ KMP vs Knuth-Morris-Pratt, 2-SAT vs 2SAT, v.v.).
2. **Mục thử thách lộn độ khó**: tab cũ `Thử thách - Giấu tag` chỉ có bài ≥ 2300,
   cần tab mới chia 5 cột độ khó chuẩn CF rating với tối thiểu 30 bài/cột.
3. **54 bài chưa phân loại trong "Thể loại khác"**: cần phân loại chính xác
   vào 8 nhóm CP cụ thể.
4. **6 tab gốc phải luôn hiển thị**: không được ẩn hay xóa 6 tab nguồn
   (`Danh sách Thuật toán`, `TODOLIST`, `Note`, `No Type`, `Làm đề`, `Template / Contest`).

## 2. Việc đã hoàn thành 100% trên Google Sheet thật

### 2.1. Phân loại 54 bài tập và 1 mục kiến thức trong "Thể loại khác" — `scripts/reclassify_the_loai_khac.py`
- Toàn bộ **54 bài tập** tồn đọng trong tab "Thể loại khác" đã được phân loại chính xác:
  - `DP - Greedy`: +21 bài
  - `Graph - Tree`: +11 bài
  - `Data Structure`: +9 bài
  - `Adhoc - Mathematic`: +7 bài
  - `Brute Force`: +3 bài
  - `String`: +3 bài
- Mục kiến thức `D&C` (Divide and Conquer) được chuyển sang `Brute Force`.
- Tab `Thể loại khác` hiện có **đúng 0 bài tập** còn lại (chỉ còn lại 4 dòng kiến thức nền và tài liệu/contest không thuộc CP).
- Tab `00_Mục lục` đã được cập nhật số liệu thống kê tương ứng.
- Bằng chứng: [data/reclassify_the_loai_khac/published.json](data/reclassify_the_loai_khac/published.json) — 0 lỗi xác thực, 0 ô gốc bị ảnh hưởng.

### 2.2. Khử trùng kiến thức chuyên sâu theo Alias — `scripts/dedupe_knowledge_and_hide_old_tabs.py`
- Đã áp dụng `ALIAS_MAP` gồm 27 nhóm đồng nghĩa trên 9 tab nhóm (xử lý KMP, 2-SAT, Alien Trick, Convex Hull Trick / Li Chao, Sqrt Decomposition, Suffix Automaton, v.v.).
- Đã gộp và xóa an toàn **30 dòng kiến thức trùng lặp** (xóa theo thứ tự giảm dần chỉ số dòng, bảo toàn toàn bộ keep_rows và ghi chú).
- Cấu hình `hide_tabs = []` đảm bảo **6 tab gốc vẫn hiển thị 100%** song song.
- Bằng chứng: [data/dedupe_knowledge/published.json](data/dedupe_knowledge/published.json) — 0 lỗi xác thực.

### 2.3. Mở rộng tab "Thử thách - 5 mức độ khó" (178 bài) — `scripts/build_difficulty_challenge.py`
- Tab `Thử thách - 5 mức độ khó` (gid `1883396472`) đã được cập nhật đủ ít nhất 30 bài cho mỗi cột theo Codeforces rating chính thức:
  - `< 2100`: **58 bài**
  - `2100 - 2299`: **30 bài** (bổ sung 10 bài classic nhiều người giải nhất từ CF snapshot)
  - `2300 - 2499`: **30 bài**
  - `2500 - 2699`: **30 bài** (bổ sung 18 bài classic)
  - `2700+`: **30 bài** (bổ sung 17 bài classic)
  - **Tổng cộng: 178 bài thử thách**.
- Đã thiết lập Data Validation (checkbox AC), ô thời gian làm, số lần nộp, tô màu tự động khi AC.
- Bằng chứng: [data/difficulty_challenge/published.json](data/difficulty_challenge/published.json) — 0 lỗi xác thực.

### 2.4. Trạng thái hiện tại của toàn bộ Google Sheet
- **6 tab gốc**: `Danh sách Thuật toán`, `TODOLIST`, `Note`, `No Type`, `Làm đề`, `Template / Contest` đều ở trạng thái `hidden = False` (hiển thị đầy đủ, nguyên vẹn dữ liệu).
- **Tab 00_Mục lục**: Đã cập nhật chính xác số lượng bài tập và kiến thức sau khi dọn.
- **Tab Thể loại khác**: 0 bài tập tồn đọng.
- **Tab Thử thách - 5 mức độ khó**: 178 bài phân bổ đều theo 5 dải rating.
