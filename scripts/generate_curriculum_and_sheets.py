"""Generate the CP roadmap, Excel and Notion CSV offline from shared data.

python scripts/generate_curriculum_and_sheets.py [--output-dir DIRECTORY]
Refresh sources separately with scripts/refresh_curriculum_sources.py.
Practice_Log entries are preserved by problem ID when regenerating Excel.
"""

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.curriculum import MODULES, TIERS, load_problems, teaching_plan

FIELDS = [
    ("ID", "ID", 21), ("Problem_Name", "Problem Name", 34),
    ("Platform", "Platform", 15), ("Topic", "Topic", 32), ("Tier", "Learning Tier", 24),
    ("Modules", "Modules", 18), ("Difficulty_Rating", "Official CF Rating", 18),
    ("Rating_Source", "Rating Source", 30), ("Native_Rating", "Native OJ Rating", 18),
    ("Solved_Count", "Solved Count (snapshot)", 22),
    ("Pedagogical_Recommendation", "Teaching Recommendation", 65),
    ("Key_Techniques", "Key Techniques", 48), ("URL", "Problem URL", 45),
    ("Editorial_URL", "Editorial URL (verified only)", 45),
    ("Verification_Status", "Verification Status", 25),
    ("Source_URL", "Metadata Source", 45), ("Checked_Date", "Source Checked", 16),
    ("Source_Note", "Source Note", 55),
]
LOG_FIELDS = ["Status", "Attempt_Date", "Minutes", "Hints_Used", "Takeaway", "Next_Review"]
STATUSES = ["Not started", "Attempted", "Accepted", "Upsolved", "Review"]


def get_curated_problems_data():
    return load_problems()


def format_sheet(sheet, widths, *, filters=True):
    for cell in sheet[1]:
        cell.font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F497D")
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    sheet.row_dimensions[1].height = 32
    for index, width in enumerate(widths, 1):
        sheet.column_dimensions[get_column_letter(index)].width = width
    colors = dict(zip(TIERS, ("E2EFDA", "DDEBF7", "FFF2CC", "FCE4D6")))
    for row in sheet.iter_rows(min_row=2):
        sheet.row_dimensions[row[0].row].height = 48
        for cell in row:
            cell.font = Font(name="Segoe UI", size=10)
            cell.border = Border(bottom=Side(style="hair", color="D9E2F3"))
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            if isinstance(cell.value, str) and cell.value.startswith("https://"):
                cell.hyperlink = cell.value
                cell.font = Font(name="Segoe UI", size=10, color="0563C1", underline="single")
            if isinstance(cell.value, str) and cell.value in colors:
                cell.fill = PatternFill("solid", fgColor=colors[cell.value])
    sheet.freeze_panes = "B2"
    if filters:
        sheet.auto_filter.ref = sheet.dimensions


def previous_log(path):
    if not path.exists():
        return {}
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=False)
    try:
        if "Practice_Log" not in workbook.sheetnames:
            return {}
        rows = workbook["Practice_Log"].iter_rows(values_only=True)
        headers = next(rows)
        result = {}
        for row in rows:
            record = dict(zip(headers, row))
            if record.get("ID"):
                result[record["ID"]] = {field: record.get(field) for field in LOG_FIELDS}
        return result
    finally:
        workbook.close()


def generate_styled_excel(problems, output_path):
    saved = previous_log(output_path)
    workbook = openpyxl.Workbook()
    overview = workbook.active
    overview.title = "Read_Me"
    overview.append(["Mục", "Nội dung"])
    notes = [
        ("Danh mục", f"{len(problems)} bài chọn lọc; {len(MODULES)} module; 36 tuần."),
        ("Learning Tier", "Thứ tự học theo kiến thức tiên quyết; không phải rating chính thức của bài."),
        ("Official CF Rating", "Chỉ điền rating lấy từ Codeforces API. Ô trống nghĩa là không có rating CF chính thức."),
        ("Native OJ Rating", "Rating gốc của OJ, không quy đổi sang thang Codeforces."),
        ("Solved Count", "Snapshot theo Source Checked; không dùng để đảm bảo chất lượng bài."),
        ("Nguồn", "Xem Sources. HTTP 403 hoặc timeout là chưa xác minh trực tiếp, không kết luận link hỏng."),
        ("Khối lượng", "Ưu tiên bài bắt buộc. Gợi ý 8–12 giờ/tuần nền tảng, 12–18 giờ/tuần nâng cao; điều chỉnh theo năng lực."),
        ("Ôn tập", "Tuần 12/24/36 dùng lại bài đã học. Nếu còn nhớ lời giải, chọn bài thay thế cùng module."),
        ("Tiến độ", "Điền Practice_Log; trạng thái và ghi chú được giữ theo ID khi sinh lại workbook."),
        ("Trạng thái", "Accepted: tự giải; Upsolved: giải sau gợi ý/editorial; Review: cần ôn lại."),
        ("Giới hạn", "Lộ trình không bảo đảm rating hay giải thưởng; Tier 4 có nhánh học tiếp ngoài 36 tuần."),
        ("Thư viện cũ", "Full_Master_Library giữ dữ liệu gốc riêng; chưa được rà soát như danh mục chọn lọc."),
    ]
    for note in notes:
        overview.append(note)
    end = len(problems) + 1
    overview.append(["Đã hoàn thành (Accepted + Upsolved)", f'=COUNTIF(Practice_Log!D2:D{end},"Accepted")+COUNTIF(Practice_Log!D2:D{end},"Upsolved")'])
    overview.append(["Tỷ lệ hoàn thành", f"=B{overview.max_row}/{len(problems)}"])
    overview.cell(overview.max_row, 2).number_format = "0.0%"
    format_sheet(overview, [38, 115], filters=False)

    orders = {
        "All_Curated_Problems": problems,
        "By_Topic": sorted(problems, key=lambda p: (p["Topic"], p["Difficulty_Rating"] or 0, p["ID"])),
        "By_Difficulty": sorted(problems, key=lambda p: (p["Difficulty_Rating"] is None, p["Difficulty_Rating"] or TIERS.index(p["Tier"]), p["ID"])),
    }
    for title, items in orders.items():
        sheet = workbook.create_sheet(title)
        sheet.append([label for _, label, _ in FIELDS])
        for problem in items:
            sheet.append([", ".join(problem[field]) if isinstance(problem.get(field), list) else problem.get(field) for field, _, _ in FIELDS])
        format_sheet(sheet, [width for _, _, width in FIELDS])

    lookup = {p["ID"]: p for p in problems}
    syllabus = workbook.create_sheet("Teaching_Syllabus")
    syllabus.append(["Tuần", "Chuyên đề", "Modules", "Bắt buộc (ID)", "Mở rộng (ID)", "Mục tiêu đầu ra", "Loại"])
    assignments = workbook.create_sheet("Weekly_Problems")
    assignments.append(["Tuần", "Vai trò", "ID", "Tên bài", "Platform", "URL"])
    for week in teaching_plan():
        syllabus.append([week["week"], week["topic"], ", ".join(week["modules"]),
                         ", ".join(week["required"]), ", ".join(week["optional"]), week["outcome"], week["kind"]])
        for field, role in [("required", "Ôn tập" if week["kind"] == "review" else "Bắt buộc"), ("optional", "Mở rộng")]:
            for pid in week[field]:
                p = lookup[pid]
                assignments.append([week["week"], role, pid, p["Problem_Name"], p["Platform"], p["URL"]])
    format_sheet(syllabus, [8, 40, 18, 65, 60, 90, 12])
    format_sheet(assignments, [8, 16, 24, 45, 16, 60])

    log = workbook.create_sheet("Practice_Log")
    log.append(["ID", "Problem Name", "URL"] + LOG_FIELDS)
    for p in problems:
        previous = saved.get(p["ID"], {})
        log.append([p["ID"], p["Problem_Name"], p["URL"]] +
                   [previous.get(field) if previous.get(field) is not None else ("Not started" if field == "Status" else None) for field in LOG_FIELDS])
    format_sheet(log, [24, 40, 50, 18, 18, 12, 20, 80, 18])
    validation = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
    validation.errorTitle = "Trạng thái không hợp lệ"
    validation.error = "Chọn một trạng thái trong danh sách."
    validation.showErrorMessage = True
    log.add_data_validation(validation)
    validation.add(f"D2:D{log.max_row}")

    source_sheet = workbook.create_sheet("Sources")
    source_sheet.append(["ID", "Problem URL", "Status", "Source", "Checked", "Note"])
    for p in problems:
        source_sheet.append([p["ID"], p["URL"], p["Verification_Status"], p["Source_URL"], p["Checked_Date"], p["Source_Note"]])
    format_sheet(source_sheet, [24, 55, 27, 60, 16, 90])

    master = ROOT / "master_cp_data.xlsx"
    if master.exists():
        source_workbook = openpyxl.load_workbook(master, read_only=True, data_only=True)
        try:
            if "Exercises" in source_workbook.sheetnames:
                library = workbook.create_sheet("Full_Master_Library")
                for row in source_workbook["Exercises"].iter_rows(values_only=True):
                    library.append(list(row))
                format_sheet(library, [25] * library.max_column)
        finally:
            source_workbook.close()
    workbook.save(output_path)
    workbook.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT)
    args = parser.parse_args()
    problems = load_problems()
    from scripts.build_notion_roadmap import build_notion_markdown
    markdown = build_notion_markdown(problems)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "CP_Roadmap_Notion.md").write_text(markdown, encoding="utf-8")
    generate_styled_excel(problems, args.output_dir / "master_curated_problems.xlsx")
    with (args.output_dir / "master_curated_problems.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        fields = [field for field, _, _ in FIELDS] + LOG_FIELDS
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for problem in problems:
            row = {key: ", ".join(value) if isinstance(value, list) else value for key, value in problem.items()}
            row.update(Status="Not started")
            writer.writerow(row)
    print(f"Generated roadmap, CSV and Excel: {len(problems)} problems, {len(MODULES)} modules, 36 weeks.")
    print("Verification:", dict(Counter(p["Verification_Status"] for p in problems)))
    print("Output:", args.output_dir.resolve())


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
