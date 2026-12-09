"""Maintain the archived detailed roadmap and its existing study workbook.

Offline generation: python scripts/build_knowledge_study.py
Refresh metadata separately: python scripts/refresh_study_sources.py
Existing Markdown notes/statuses and supported Excel note columns are preserved.
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import openpyxl
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.generate_curriculum_and_sheets import format_sheet

ROADMAP = ROOT / "data/roadmap_archive/CP_Knowledge_Roadmap.md"
WORKBOOK_NAME = "CP_Learning_Notes.xlsx"
RELATIONS = {"D": "Trực tiếp", "P": "Bước đệm", "B": "Một nhánh"}
TOPIC_STATES = ["Chưa học", "Đang học", "Đã hiểu", "Cần ôn"]
PROBLEM_STATES = ["Chưa làm", "Đang làm", "AC tự giải", "AC sau gợi ý", "Cần làm lại"]
TOPIC_FIELDS = ["Trạng thái", "Ý chính tự diễn giải", "Điều kiện áp dụng", "Độ phức tạp",
                "Lỗi / phản ví dụ", "Ví dụ tự nghĩ", "Câu hỏi chưa rõ", "Ngày học", "Ngày ôn lại", "Link ghi chú riêng"]
PROBLEM_FIELDS = ["Trạng thái", "Ghi chú / bài học", "Phút làm", "Mức gợi ý", "Ngày làm", "Ngày làm lại"]
SECTION = re.compile(r'(^### (?P<id>\d{2}\.\d+)\. (?P<title>[^\n]+)\n)(?P<body>.*?)(?=^### \d|^<a id="(?:k\d{2}|dependencies|distinctions|sources)"|^## |\Z)', re.M | re.S)


def load_data():
    plan = json.loads((ROOT / "data/knowledge_study_plan.json").read_text(encoding="utf-8"))
    sources = json.loads((ROOT / "data/study_problem_sources.json").read_text(encoding="utf-8"))["problems"]
    return plan, sources


def validate(plan, sources, markdown):
    sections = [(m["id"], m["title"]) for m in SECTION.finditer(markdown)]
    if sections != [(t["topic_id"], t["topic"]) for t in plan]:
        raise ValueError("Study topics do not match the roadmap headings/order")
    ids = [t["topic_id"] for t in plan]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate topic ID")
    expected = set()
    for topic in plan:
        entries = topic["problems"]
        if len(entries) != 3 or len({p["problem_id"] for p in entries}) != 3:
            raise ValueError(f"Topic {topic['topic_id']} needs exactly three distinct problems")
        for entry in entries:
            pid = entry["problem_id"]
            expected.add(pid)
            if pid not in sources:
                raise ValueError(f"Missing official source: {pid}")
            if entry["relation"] not in RELATIONS or not entry["focus"].strip():
                raise ValueError(f"Missing application rationale: {topic['topic_id']}/{pid}")
            source = sources[pid]
            if not all(source.get(key) for key in ("name", "url", "source", "checked", "verification")):
                raise ValueError(f"Incomplete metadata: {pid}")
            host = urlparse(source["url"]).netloc
            if urlparse(source["url"]).scheme != "https" or host not in {
                "codeforces.com", "cses.fi", "judge.yosupo.jp", "www.luogu.com.cn", "oj.uz"
            }:
                raise ValueError(f"Unexpected problem URL: {pid}")
            if source.get("rating") is not None and source["platform"] != "Codeforces":
                raise ValueError(f"Non-CF problem has CF rating: {pid}")
            if source["verification"] == "unverified":
                raise ValueError(f"Unverified problem: {pid}")
    if expected != sources.keys():
        raise ValueError("Source snapshot must contain precisely the referenced problems")


def escape(value):
    return str(value).replace("|", "\\|").replace("\n", "<br>")


def inline_progress(block):
    saved = {}
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        cells = [part.strip() for part in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) != 7:
            continue
        match = re.match(r"\[([^ ]+) — ", cells[1])
        if match:
            saved[match.group(1)] = (cells[5], cells[6])
    return saved


def study_block(topic, sources, previous=""):
    key = topic["topic_id"]
    saved = inline_progress(previous)
    note_pattern = re.compile(rf"<!-- note:{re.escape(key)}:start -->.*?<!-- note:{re.escape(key)}:end -->", re.S)
    old_note = note_pattern.search(previous)
    note = old_note.group(0) if old_note else f"""<!-- note:{key}:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:{key}:end -->"""
    lines = [f"<!-- study:{key}:start -->", f'<a id="practice-{key.replace(chr(46), chr(45))}"></a>', "",
             "**Áp dụng — 3 bài mẫu**", "",
             "| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |",
             "| :---: | :--- | :--- | :--- | :---: | :--- | :--- |"]
    for index, entry in enumerate(topic["problems"], 1):
        pid = entry["problem_id"]
        source = sources[pid]
        status, comment = saved.get(pid, ("Chưa làm", ""))
        label = f"[{pid} — {escape(source['name'])}]({source['url']})"
        lines.append(f"| {index} | {label} | {RELATIONS[entry['relation']]} | {escape(entry['focus'])} | {source.get('rating') or '—'} | {status} | {comment} |")
    lines.extend(["", note, f"<!-- study:{key}:end -->"])
    return "\n".join(lines)


def add_study_blocks(markdown, plan, sources):
    # An isolated HTML anchor needs a blank line before the next Markdown block.
    markdown = re.sub(r'(^<a id="[^"]+"></a>)\n(?!\n)', r'\1\n\n', markdown, flags=re.M)
    lookup = {topic["topic_id"]: topic for topic in plan}

    def section(match):
        key = match["id"]
        body = match["body"]
        pattern = re.compile(rf"<!-- study:{re.escape(key)}:start -->.*?<!-- study:{re.escape(key)}:end -->", re.S)
        previous = pattern.search(body)
        block = study_block(lookup[key], sources, previous.group(0) if previous else "")
        if previous:
            body = pattern.sub(lambda _: block, body, count=1)
        else:
            resource = re.search(r"\n\*\*Tài liệu", body)
            position = resource.start() if resource else len(body.rstrip())
            body = body[:position].rstrip() + "\n\n" + block + "\n\n" + body[position:].lstrip()
        return match[1] + body.rstrip() + "\n\n"

    markdown = SECTION.sub(section, markdown)
    count = sum(len(topic["problems"]) for topic in plan)
    intro = f"""<!-- study-guide:start -->
## Bảng note và bài mẫu để áp dụng

Mỗi **chuyên đề nhỏ** có ba bài ngay dưới danh sách kiến thức: {len(plan)} chuyên đề, {count} lượt bài, {len(sources)} bài khác nhau. Ba bài tập trung vào những hướng áp dụng tiêu biểu, không bao phủ toàn bộ các mục kiến thức trong một chuyên đề rộng.

- **Trực tiếp:** luyện kỹ thuật đúng chuyên đề. **Bước đệm:** luyện kiến thức tiên quyết. **Một nhánh:** luyện một hướng cụ thể của chuyên đề rộng; cột trọng tâm ghi rõ hướng đó.
- Bắt đầu từ bài 1 và chọn tiếp theo mức sẵn sàng. Thứ tự là gợi ý sư phạm trong từng chuyên đề, không cam kết rating tăng dần hoặc tất cả các bài đều dễ.
- Rating chỉ ghi cho Codeforces theo snapshot chính thức; `—` là chưa có rating CF, không phải độ khó 0. Các template Library Checker vẫn có thể đòi hỏi cài đặt chuyên sâu.
- Sau khi làm, điền **Trạng thái**, **Ghi chú của mình** và bảng note bên dưới: vì sao đúng, điều kiện áp dụng, lỗi, câu hỏi và ngày ôn.
- Cùng một bài xuất hiện ở nhiều chuyên đề để luyện góc nhìn khác. Mỗi lượt có mục tiêu riêng; có thể đọc lại lời giải/code đã viết rồi bổ sung cách tiếp cận mới.
- Với interactive, dùng chế độ luyện có interactor hoặc thiết lập interactor cục bộ theo đề. Các bài Luogu dùng tiêu đề hiển thị tiếng Anh; bảng nguồn lưu cả tiêu đề gốc.

| Công cụ ghi chép | Dùng để làm gì |
| :--- | :--- |
| [CP_Learning_Notes.xlsx](../../CP_Learning_Notes.xlsx) | Sheet **Topic_Notes** có {len(plan)} hàng để ghi kiến thức; **Practice_Log** có {count} lượt bài để ghi tiến độ. |
| [CP_Topic_Notes.csv](../../CP_Topic_Notes.csv) | Import database ghi chú chuyên đề vào Notion. |
| [CP_Sample_Problems.csv](../../CP_Sample_Problems.csv) | Import database bài mẫu, có mã chuyên đề để liên kết ghi chú. |
| Bảng trong roadmap này | Ghi trực tiếp vào ô trống khi đọc; import Markdown vào Notion nếu muốn. |

Markdown, Excel và Notion là các bản ghi độc lập, không tự đồng bộ. Bộ sinh giữ bảng note/trạng thái Markdown và các cột tiến độ Excel được hỗ trợ khi tạo lại tại cùng đường dẫn; chỉ số liệu danh mục được cập nhật từ nguồn. Xem [hướng dẫn](../../data/STUDY_README.md).
<!-- study-guide:end -->"""
    pattern = re.compile(r"<!-- study-guide:start -->.*?<!-- study-guide:end -->", re.S)
    if pattern.search(markdown):
        markdown = pattern.sub(lambda _: intro, markdown, count=1)
    else:
        marker = "## Cách đi qua bản đồ"
        markdown = markdown.replace(marker, intro + "\n\n" + marker, 1)
    return markdown


def read_saved(path):
    result = {}
    if not path.exists():
        return result
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=False)
    try:
        for title, key in [("Topic_Notes", "Topic_ID"), ("Practice_Log", "Assignment_ID")]:
            if title not in workbook.sheetnames:
                continue
            rows = workbook[title].iter_rows(values_only=True)
            headers = next(rows)
            result[title] = {}
            for values in rows:
                record = dict(zip(headers, values))
                if record.get(key):
                    result[title][record[key]] = record
    finally:
        workbook.close()
    return result


def note_values(saved, fields, default):
    return [saved[field] if saved.get(field) is not None else (default if field == "Trạng thái" else None) for field in fields]


def dropdown(sheet, column, values):
    validation = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
    validation.showErrorMessage = True
    validation.errorTitle = "Chọn trạng thái"
    validation.error = "Vui lòng chọn một trạng thái trong danh sách."
    sheet.add_data_validation(validation)
    validation.add(f"{column}2:{column}{sheet.max_row}")


def build_workbook(plan, sources, path):
    saved = read_saved(path)
    workbook = openpyxl.Workbook()
    readme = workbook.active
    readme.title = "Read_Me"
    readme.append(["Mục", "Hướng dẫn"])
    for row in [
        ("Phạm vi", f"{len(plan)} chuyên đề, 3 bài/chuyên đề, {len(plan)*3} lượt và {len(sources)} bài khác nhau."),
        ("Bắt đầu", "Chọn chuyên đề ở Topic_Notes, mở Practice_Log, làm bài rồi ghi nhận xét bằng lời của mình."),
        ("Topic_Notes", "Ghi bản chất, điều kiện, độ phức tạp, lỗi/phản ví dụ, câu hỏi và ngày ôn lại."),
        ("Practice_Log", "Trực tiếp: đúng kỹ thuật; Bước đệm: tiên quyết; Một nhánh: một hướng cụ thể của chuyên đề."),
        ("Độ khó", "Thứ tự 1/2/3 là gợi ý học, không bảo đảm tăng rating. Ô rating trống là không có rating CF chính thức."),
        ("Bài dùng lại", "Một bài có thể có nhiều lượt với mục tiêu khác nhau. Ghi tiến độ theo Assignment_ID = Topic_ID / Problem_ID."),
        ("Nguồn", "Tên, mã, rating và ngày đối chiếu ở Sources. Luogu giữ tiêu đề gốc và tên hiển thị tiếng Anh."),
        ("Bảo toàn ghi chú", "Sinh lại tại cùng đường dẫn giữ các cột ghi chú được hỗ trợ theo ID; sao lưu nếu tự thêm cột hoặc sheet."),
        ("Markdown / Excel / Notion", "Các bản ghi độc lập, không tự đồng bộ. CSV được xuất từ workbook lúc sinh, không tự cập nhật sau khi sửa Excel."),
        ("Ghi công thức", "Các ô ghi chú có thể chứa công thức Excel; khi tạo lại, công thức được giữ nguyên."),
    ]:
        readme.append(row)
    format_sheet(readme, [32, 120], filters=False)

    topics = workbook.create_sheet("Topic_Notes")
    topics.append(["Topic_ID", "Chuyên đề", "Mức"] + TOPIC_FIELDS)
    log = workbook.create_sheet("Practice_Log")
    log.append(["Assignment_ID", "Topic_ID", "Chuyên đề", "Thứ tự", "Problem_ID", "Tên bài", "URL", "Vai trò", "Trọng tâm áp dụng", "CF Rating"] + PROBLEM_FIELDS)
    for topic in plan:
        key = topic["topic_id"]
        title, _, level = topic["topic"].rpartition(" — ")
        topics.append([key, title, level] + note_values(saved.get("Topic_Notes", {}).get(key, {}), TOPIC_FIELDS, TOPIC_STATES[0]))
        for index, entry in enumerate(topic["problems"], 1):
            pid = entry["problem_id"]
            source = sources[pid]
            aid = key + "/" + pid
            log.append([aid, key, title, index, pid, source["name"], source["url"],
                        RELATIONS[entry["relation"]], entry["focus"], source.get("rating")] +
                       note_values(saved.get("Practice_Log", {}).get(aid, {}), PROBLEM_FIELDS, PROBLEM_STATES[0]))
    format_sheet(topics, [12, 52, 12, 18, 65, 60, 30, 65, 60, 55, 18, 18, 45])
    format_sheet(log, [62, 12, 48, 10, 45, 48, 62, 16, 85, 13, 18, 75, 12, 18, 18, 18])
    for sheet in (topics, log):
        sheet.freeze_panes = "D2"
        for row in range(2, sheet.max_row + 1):
            sheet.row_dimensions[row].height = 72
    dropdown(topics, "D", TOPIC_STATES)
    dropdown(log, "K", PROBLEM_STATES)
    for letter in ("K", "L"):
        for cell in topics[letter][1:]:
            cell.number_format = "yyyy-mm-dd"
    for letter in ("O", "P"):
        for cell in log[letter][1:]:
            cell.number_format = "yyyy-mm-dd"

    source_sheet = workbook.create_sheet("Sources")
    source_sheet.append(["Problem_ID", "Tên hiển thị", "Tiêu đề gốc (nếu dịch)", "Platform", "URL", "Nguồn metadata/đề", "Ngày đối chiếu", "Trạng thái nguồn", "CF Rating"])
    for pid, source in sorted(sources.items()):
        source_sheet.append([pid, source["name"], source.get("original_title"), source["platform"], source["url"], source["source"], source["checked"], source["verification"], source.get("rating")])
    format_sheet(source_sheet, [45, 55, 55, 18, 65, 95, 18, 25, 12])
    path.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(path)
    exports = {}
    for title, filename in [("Topic_Notes", "CP_Topic_Notes.csv"), ("Practice_Log", "CP_Sample_Problems.csv")]:
        exports[filename] = list(workbook[title].iter_rows(values_only=True))
    workbook.close()
    return exports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT)
    args = parser.parse_args()
    markdown = ROADMAP.read_text(encoding="utf-8")
    plan, sources = load_data()
    validate(plan, sources, markdown)
    output = args.output_dir
    output.mkdir(parents=True, exist_ok=True)
    updated = add_study_blocks(markdown, plan, sources)
    exports = build_workbook(plan, sources, output / WORKBOOK_NAME)
    markdown_output = ROADMAP if output.resolve() == ROOT.resolve() else output / ROADMAP.name
    markdown_output.write_text(updated, encoding="utf-8")
    for filename, rows in exports.items():
        with (output / filename).open("w", encoding="utf-8-sig", newline="") as stream:
            csv.writer(stream).writerows(rows)
    print(f"Generated {len(plan)} note tables and {len(plan)*3} sample assignments ({len(sources)} unique problems).")
    print("Output:", output.resolve())


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
