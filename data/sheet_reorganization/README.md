# Sắp xếp Google Sheet theo 9 nhóm

Nguồn: https://docs.google.com/spreadsheets/d/1YFx9kPEHf_OJk3snWNTh-OHWhbZpWEXorI7rlCzEm_o/edit

**Trạng thái: đã cập nhật Google Sheet ngày 21/10/2026 và kiểm tra sau khi ghi.**

Mở [00_Mục lục](https://docs.google.com/spreadsheets/d/1YFx9kPEHf_OJk3snWNTh-OHWhbZpWEXorI7rlCzEm_o/edit#gid=1883396461).
Đã thêm mục lục và 9 tab: 599 bài tập (267 bài cũ, 332 bài bổ sung),
262 mục kiến thức, cùng tài liệu và contest. Đã đối chiếu 14.778 ô mới,
không có sai khác; 1.861 ô có nội dung/ghi chú ở 6 tab gốc không thay đổi.
54 bài chưa đủ thông tin phân loại nằm trong Thể loại khác, có ghi ở cột Cần xem lại.

Chi tiết: [kết quả kiểm tra](published.json), [bản live sau cập nhật](live_after.json),
[nội dung đã gửi](published_requests.json). Bản Excel/CSV là bản chuẩn bị;
Google Sheet lấy lại nhận xét và solution hiện tại ngay trước lúc ghi.

- [Bản đã chia nhóm](CP_9_Nhom_Kien_Thuc.xlsx): 9 nhóm + mục lục và giữ cả 6 tab gốc.
- [CSV cùng dữ liệu phân nhóm](CP_9_Nhom_Kien_Thuc.csv).
- [Bản tải gốc, chưa xử lý](Google_Sheet_Goc_2026-10-21.xlsx).
- [Kế hoạch dữ liệu](plan.json), [thống kê](summary.json).

Bản chuẩn bị có 599 bài: 267 bài từ sheet sau khi gom các lần xuất hiện trùng,
và 332 bài bổ sung từ danh mục/nhật ký `.xlsx`, `.csv` đã tạo trong dự án.
Kiến thức được lấy từ roadmap 5 phần và các mục kiến thức/template trong sheet gốc.

Mỗi bài có một nhóm chính và có thể có các nhóm liên quan. Nhận xét, trạng thái và
link kèm theo từ các lần xuất hiện trùng được cộng gộp, kèm địa chỉ ô gốc. Các
trạng thái mâu thuẫn vẫn được giữ để người học đối chiếu. Link trong ô ghi kỹ thuật
cũng được giữ, vì một số ô đó thực tế trỏ tới solution.

Trong mỗi nhóm: kiến thức trước, tài liệu, bài tập rồi contest. Mức học 1–5 theo
roadmap là gợi ý; CF rating lấy từ snapshot chính thức ngày 19/10/2026. Những bài
chưa có dữ liệu độ khó nằm cuối nhóm. Các bài chưa đủ dữ liệu phân loại được đưa
vào Thể loại khác và ghi rõ ở cột Cần xem lại. Không suy đoán rating CF cho OJ khác.

Tên nhóm Interactive bị rút gọn trong Excel do giới hạn tên tab 31 ký tự; kế hoạch
Google Sheets giữ đủ tên `Interactive - Output-only - Communicative`.

## Thiết lập tài khoản dịch vụ

1. Vào [Google Cloud Console](https://console.cloud.google.com/), chọn/tạo project
   `CP Sheets`.
2. Vào APIs & Services → Library, bật **Google Sheets API** trong đúng project đó.
3. Vào IAM & Admin → Service Accounts → Create service account; đặt tên
   `cp-sheet-organizer`. Bỏ trống các vai trò Google Cloud tùy chọn rồi hoàn tất.
4. Mở tài khoản vừa tạo → Keys → Add key → Create new key → JSON → Create.
5. Đặt file vừa tải tại `D:\0.CP\Webcanhan\service_account.json`.
   Đường dẫn này đã nằm trong `.gitignore`. Không đưa nội dung khóa vào chat hoặc Git.
   Tài khoản này dành riêng cho công cụ sắp xếp, tách khỏi cấu hình website học tập.
6. Sao chép `client_email` trong file. Mở Google Sheet nguồn → Chia sẻ → thêm
   địa chỉ đó với quyền **Editor / Người chỉnh sửa**, bỏ chọn thông báo rồi lưu.

Quyền trên Google Sheet được cấp bằng chia sẻ tài liệu, độc lập với vai trò IAM
trên project. Không cần cấp vai trò quản trị hay domain-wide delegation cho việc này.

Nguồn chính thức: [bật API](https://developers.google.com/workspace/guides/enable-apis),
[tạo tài khoản và chia sẻ Sheets](https://developers.google.com/workspace/guides/create-credentials#service-account-credentials),
[tạo khóa JSON](https://cloud.google.com/iam/docs/keys-create-delete).

## Cập nhật trực tiếp khi đã có quyền ghi

Từ thư mục dự án:

```powershell
python scripts/organize_cp_sheet.py publish
```

Công cụ đọc lại dữ liệu thật, kiểm tra link/vị trí bài và lấy nhận xét, notes,
solution hiện tại trước khi ghi. Một bản JSON của dữ liệu live được lưu trước khi
tạo các tab mới. Công cụ không xóa tab, không clear dữ liệu, không ghi vào ô của
6 tab gốc. Threaded comments vẫn ở tab gốc; các dòng đã phân loại có link quay
về hàng gốc để mở lại. Không khẳng định bản xuất Excel chứa threaded comments.

Nếu một tab đích đã tồn tại, công cụ dừng để bảo vệ chỉnh sửa trên tab đó.
Nếu bài đã đổi vị trí hoặc đổi link sau lúc chuẩn bị, cần tải lại và prepare lại.
Không tự chạy lại một lần ghi bị timeout khi chưa kiểm tra trạng thái trên Sheets.

Lệnh chuẩn bị lại offline, sau khi có bản nguồn mới:

```powershell
python scripts/organize_cp_sheet.py prepare --source PATH_TO_SOURCE.xlsx
```
