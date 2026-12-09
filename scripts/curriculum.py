"""Shared teaching plan and problem assignments for Markdown, CSV and Excel."""

import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent

TIERS = ("Tier 1: Basic", "Tier 2: Intermediate", "Tier 3: Hard", "Tier 4: Insane")

# The module tier describes prerequisites, not a problem's official CF rating.
# IDs refer to data/curated_problems.json; order within each module is intentional.
MODULES = {
    "1.1": ("C++ & STL", "Đọc giới hạn, chọn kiểu số, dùng STL và phân tích thời gian/bộ nhớ.", "CF-4A CF-231A CF-158A CSES-1068 CSES-1083 CSES-1069"),
    "1.2": ("Prefix Sum & Difference Array", "Tổng đoạn 1D/2D, mảng hiệu; phân biệt cập nhật offline và truy vấn online.", "CSES-1646 DMOJ-dmopc14c2p4 CSES-1652 CF-433B CF-1398C CSES-1662"),
    "1.3": ("Two Pointers & Sliding Window", "Chứng minh con trỏ đơn điệu; tổng cửa sổ trượt cần điều kiện không âm.", "CF-381A CSES-1640 CF-279B CSES-1660 CSES-1141 CF-676C"),
    "1.4": ("Binary Search", "Viết hàm kiểm tra đơn điệu, xác định cận và tránh tràn số.", "CF-706B CSES-1620 CSES-1085 CF-1201C CF-1118D2"),
    "1.5": ("Number Theory", "GCD, sàng nguyên tố, phân tích thừa số và lũy thừa modulo.", "CSES-1095 CSES-1713 CF-230B CSES-1081 CSES-1712"),
    "1.6": ("Monotonic Stack & Deque", "Giải thích mỗi phần tử được thêm/xóa tối đa một lần.", "CSES-1645 VNOI-c11pairs CSES-1644 CF-817D"),
    "1.7": ("Disjoint Set Union", "Nén đường, union by size; phân biệt DSU với DSU on tree.", "VNOI-ioibin CSES-1676 CF-25D CSES-1666"),
    "1.8": ("Basic DP", "Xác định trạng thái, chuyển trạng thái, điều kiện đầu và truy vết.", "CSES-1633 CSES-1634 CSES-1158 CSES-1145 VNOI-qbstr CSES-1638 CSES-1639"),
    "1.9": ("DFS, BFS & DAG", "Duyệt đủ thành phần, truy vết đường đi và kiểm tra chu trình trước topo.", "CSES-1192 CSES-1667 CSES-1193 CSES-1668 CSES-1679 CSES-1680 CSES-1681 CF-500A"),
    "1.10": ("Basic String", "Prefix function/KMP, trie; phân biệt tiền tố với mảng tổng tiền tố.", "CSES-1753 CSES-1732 CSES-1733 MARISA-237 CF-1200E"),
    "1.11": ("Binary Lifting & LCA", "Tiền xử lý tổ tiên, độ sâu; kiểm tra gốc và bước nhảy vượt cây.", "CSES-1687 CSES-1688 CSES-1135 CSES-1136"),
    "2.1": ("Shortest Path & MST", "Dijkstra cần trọng số không âm; Kruskal dùng DSU; kiểm tra liên thông.", "CSES-1671 CSES-1672 CF-20C CSES-1195 CSES-1675"),
    "2.2": ("SCC, Bridges & Articulation", "Low-link, SCC condensation; cạnh cha cần nhận diện bằng ID khi có đa cạnh.", "CSES-1682 CSES-1683 CF-427C CF-118E CSES-2076 CSES-2077"),
    "2.3": ("Segment Tree & Lazy Propagation", "Xác định phép gộp và phần tử trung hòa; thứ tự hợp thành nhãn add/set.", "CSES-1649 CF-339D CSES-1143 CSES-1651 CSES-1735 VNOI-qmax VNOI-qmax2 DMOJ-dmopc15c1p6"),
    "2.4": ("Fenwick Tree", "Point update/prefix query, nén tọa độ, offline sweep và BIT 2D.", "CSES-1648 CSES-1144 VNOI-kquery CSES-1739"),
    "2.5": ("Euler Tour & Rerooting", "Cây con thành đoạn; chứng minh phép chuyển khi đổi gốc.", "CSES-1137 CSES-1132 CSES-1133 CF-1187E"),
    "2.6": ("DSU on Tree", "Gộp nhỏ vào lớn; phân biệt sao chép set O(N log²N) với sack O(N log N).", "CSES-1139 CF-600E CF-570D"),
    "2.7": ("Combinatorics & Modulo", "Nghịch đảo chỉ tồn tại khi gcd(a,m)=1; factorial modulo cần n<m.", "CSES-1079 CSES-1715 CSES-1716 CSES-1717 CF-300C"),
    "2.8": ("Digit, Range, Bitmask & SOS DP", "Giới hạn trạng thái, leading zero, tight; phân biệt bitmask với SOS DP.", "CSES-2220 CF-1036C CSES-1097 CSES-1653 CSES-1690 CF-165E"),
    "2.9": ("Basic Geometry & Sweep Line", "Cross product bằng kiểu số đủ rộng, biên giao nhau, sự kiện cùng tọa độ.", "CSES-2189 CSES-2190 CSES-2191 CSES-2193 CSES-1740"),
    "2.10": ("Meet in the Middle", "Sinh hai nửa, giữ số lần xuất hiện khi đếm và chọn cách kết hợp.", "CSES-1628 CSES-1623 CF-888E CF-1006F"),
    "3.1": ("Mo & Sqrt Decomposition", "Truy vấn offline, add/remove đảo được; đối chiếu với lời giải BIT offline.", "CSES-1734 CF-220B CF-86D SPOJ-COT2"),
    "3.2": ("HLD & Centroid Decomposition", "HLD tách đường đi; centroid chia theo kích thước, tránh đếm trùng cặp.", "CSES-2134 CF-343D CSES-2079 CF-321C CSES-2080 CSES-2081"),
    "3.3": ("DP Optimization", "Chứng minh opt đơn điệu trước D&C; Knuth có điều kiện riêng; deque cần cửa sổ hợp lệ.", "CSES-2086 CF-321E CF-868F CSES-2087 CSES-2088"),
    "3.4": ("Bipartite Matching", "Đường tăng, Hopcroft–Karp, König; matching có trọng số dùng Hungarian/flow.", "CSES-1696 CF-1139E CSES-2129"),
    "3.5": ("Block-Cut Tree", "Thành phần song liên thông đỉnh và quan hệ với đỉnh khớp; cần low-link và HLD.", "CF-487E CF-962F"),
    "3.6": ("Matrix, Möbius & Expectation", "Lũy thừa ma trận, đảo Möbius; kỳ vọng tuyến tính không cần độc lập.", "CSES-1722 CSES-1723 CSES-2417 CSES-1725 CSES-1726 CF-1265E"),
    "3.7": ("Convex Hull", "Monotone chain, điểm thẳng hàng, tích có hướng; bài khoảng cách gần nhất là nhánh mở rộng.", "CSES-2195 CSES-2194 CF-166B"),
    "3.8": ("Game Theory", "Nim-sum, trạng thái thắng/thua, mex; kiểm tra luật misère riêng.", "CSES-1098 CSES-1099 CSES-1097 CSES-2207 CF-15C"),
    "3.9": ("Parallel Binary Search & Ternary Search", "PBS cần mốc thời gian đơn điệu; tam phân cần hàm đơn đỉnh.", "OJUZ-POI11-met CF-780B CF-439D"),
    "4.1": ("CHT & Aliens Trick", "Phân biệt CHT có thứ tự và Li Chao; WQS cần chứng minh và quy tắc hòa.", "CSES-2084 CSES-2085 CF-319C CF-1083E OJUZ-IOI16-aliens"),
    "4.2": ("Flow, Min-Cut & MCMF", "Mạng dư, cạnh ngược, mô hình min-cut; MCMF cần xử lý chi phí và thế đỉnh.", "CSES-1694 CSES-1695 CSES-1711 CF-1082G CSES-2130 CSES-2129"),
    "4.3": ("2-SAT", "Mỗi mệnh đề hai literal sinh hai cung; kiểm tra biến và phủ định cùng SCC.", "CSES-1684 CF-1215F"),
    "4.4": ("Miller–Rabin, Pollard–Rho & CRT", "Tránh tràn nhân modulo; base Miller–Rabin phải đúng miền 64-bit; CRT cần điều kiện tương thích.", "CF-1033D CSES-3396"),
    "4.5": ("Persistent Tree, Li Chao & Treap", "Path copying, split/merge, lazy reversal; persistent đếm >k khác truy vấn kth.", "CSES-1737 VNOI-kquery CSES-2073 CSES-2072 CSES-2085"),
    "4.6": ("Dynamic Trees", "Link/cut/evert và lazy reverse trong splay; luyện sau HLD, DSU và treap.", "CF-1137F CF-117E"),
    "4.7": ("Advanced String", "Trie DP, Aho–Corasick, suffix array/LCP và suffix automaton; chọn theo yêu cầu.", "CSES-1731 CSES-2102 CSES-2103 CSES-2104 CSES-2105 CSES-2108 CSES-2109 MARISA-639"),
    "4.8": ("Interactive & Constructive", "Giao thức hỏi/đáp, flush, giới hạn truy vấn; chứng minh cấu hình trước khi code.", "CF-1520F1 CF-1470D CF-1355D"),
}

# Week, topic, modules, required problems, optional problems, measurable outcome.
LESSONS = [
    (1, "C++ & STL", "1.1", "CF-4A CF-231A CSES-1068 CSES-1083", "CF-158A CSES-1069", "Tự viết I/O, chọn long long và phân tích độ phức tạp 4 lời giải."),
    (2, "Prefix Sum & Difference Array", "1.2", "CSES-1646 DMOJ-dmopc14c2p4 CSES-1652 CF-433B", "CF-1398C CSES-1662", "Giải thích truy vấn O(1), làm đúng biên 1D/2D và tự kiểm tra mảng hiệu."),
    (3, "Two Pointers", "1.3", "CF-381A CSES-1640 CF-279B CSES-1660", "CSES-1141 CF-676C", "Chứng minh tổng số bước O(N); nêu phản ví dụ nếu mảng có số âm."),
    (4, "Binary Search", "1.4", "CF-706B CSES-1620 CSES-1085 CF-1201C", "CF-1118D2", "Tự viết check đơn điệu, cận tìm kiếm và kiểm tra tràn số."),
    (5, "Monotonic Stack & Deque", "1.6", "CSES-1645 VNOI-c11pairs CSES-1644", "CF-817D", "Giải thích bất biến stack/deque và phân tích amortized O(N)."),
    (6, "Number Theory", "1.5", "CSES-1095 CSES-1713 CF-230B CSES-1081", "CSES-1712", "Tự cài gcd, sàng và powmod; kiểm tra 1, số chính phương, số lớn."),
    (7, "DFS & BFS", "1.9", "CSES-1192 CSES-1667 CSES-1193 CSES-1668", "CF-500A", "Duyệt đồ thị không liên thông, truy vết BFS và xử lý stack sâu."),
    (8, "DSU & DAG", "1.7 1.9", "VNOI-ioibin CSES-1676 CF-25D CSES-1679", "CSES-1680 CSES-1681", "Tự cài union by size; nhận diện chu trình trước khi dùng topo."),
    (9, "DP cơ bản", "1.8", "CSES-1633 CSES-1634 CSES-1158 CSES-1638", "CSES-1639", "Viết trạng thái/chuyển trạng thái, kiểm tra thứ tự duyệt balo 0/1."),
    (10, "LIS, LCS & Meet in the Middle", "1.8 2.10", "CSES-1145 VNOI-qbstr CSES-1623 CSES-1628", "CF-888E CF-1006F", "Phân biệt subsequence/substring; ghép hai nửa và đếm phần tử trùng."),
    (11, "Chuỗi, KMP & Trie", "1.10", "CSES-1753 CSES-1732 CSES-1733 MARISA-237", "CF-1200E", "Tự viết prefix function và giải thích quy tắc fallback."),
    (13, "Shortest Path", "2.1", "CSES-1671 CSES-1672 CF-20C CSES-1195", "", "Chọn BFS/Dijkstra/Floyd đúng điều kiện và truy vết đường đi."),
    (14, "MST & ôn DSU", "2.1 1.7", "CSES-1675 CSES-1666", "CF-25D", "Cài Kruskal, phát hiện đồ thị không liên thông; stress test cây khung nhỏ."),
    (15, "SCC, Cầu & Khớp", "2.2", "CSES-1682 CSES-1683 CF-427C CF-118E", "CSES-2076 CSES-2077", "Tự cài low-link, nén SCC; kiểm tra đa cạnh và thành phần rời."),
    (16, "Segment Tree", "2.3", "CSES-1649 CF-339D CSES-1143", "VNOI-qmax", "Xác định phép gộp/identity; đi trên cây tìm vị trí đầu thỏa mãn."),
    (17, "Lazy Propagation", "2.3", "CSES-1651 CSES-1735 VNOI-qmax2", "DMOJ-dmopc15c1p6", "Hợp thành add/set đúng thứ tự; đối chiếu với mảng brute force."),
    (18, "Fenwick & Offline Sweep", "2.4", "CSES-1648 CSES-1144 VNOI-kquery CSES-1739", "", "Đếm phần tử >k bằng offline BIT; giải thích nén tọa độ."),
    (19, "Binary Lifting & LCA", "1.11", "CSES-1687 CSES-1688 CSES-1135", "CSES-1136", "Truy vấn tổ tiên, LCA và khoảng cách O(log N)."),
    (20, "Euler Tour & Rerooting", "2.5", "CSES-1137 CSES-1132 CSES-1133", "CF-1187E", "Chuyển truy vấn cây con thành đoạn và suy ra công thức đổi gốc."),
    (21, "DSU on Tree", "2.6", "CSES-1139 CF-600E", "CF-570D", "Phân biệt độ phức tạp small-to-large set và sack dùng mảng đếm."),
    (22, "Modulo & Tổ hợp", "2.7", "CSES-1079 CSES-1715 CSES-1716 CSES-1717", "CF-300C", "Giải thích điều kiện nghịch đảo; tiền xử lý factorial/invfactorial."),
    (23, "Digit, Range & Bitmask DP", "2.8", "CSES-2220 CF-1036C CSES-1097 CSES-1653", "CSES-1690 CF-165E", "Chọn trạng thái đủ thông tin; ước tính số trạng thái trước khi cài."),
    (25, "Mo & Sqrt Decomposition", "3.1", "CSES-1734 CF-220B CF-86D", "SPOJ-COT2", "Viết add/remove đảo được; so sánh Mo với BIT offline."),
    (26, "Heavy-Light Decomposition", "3.2", "CSES-2134 CF-343D", "", "Chia đường đi thành O(log N) đoạn; stress test so với duyệt đường đi."),
    (27, "Centroid Decomposition", "3.2", "CSES-2079 CF-321C CSES-2080", "CSES-2081", "Phân rã cân bằng; đếm đường đi qua centroid không trùng."),
    (28, "Matching & 2-SAT", "3.4 4.3", "CSES-1696 CF-1139E CSES-1684", "CF-1215F CSES-2129", "Mô hình hóa ghép cặp và mệnh đề; truy vết nghiệm hợp lệ."),
    (29, "DP Optimization", "3.3", "CSES-2086 CF-321E", "CF-868F CSES-2087 CSES-2088", "Chứng minh opt đơn điệu; so sánh lời giải tối ưu với O(KN²)."),
    (30, "Geometry & Convex Hull", "2.9 3.7", "CSES-2189 CSES-2190 CSES-2191 CSES-2195", "CSES-1740 CSES-2193 CF-166B", "Xử lý thẳng hàng, điểm trùng, biên đa giác và tràn cross product."),
    (31, "Game Theory", "3.8", "CSES-1098 CSES-1099 CF-15C", "CSES-2207", "Chứng minh thắng/thua; phân biệt Nim thường với misère."),
    (32, "Matrix, Möbius & Kỳ vọng", "3.6", "CSES-1722 CSES-1723 CSES-2417", "CSES-1725 CSES-1726 CF-1265E", "Tự cài ma trận, suy ra công thức đếm coprime; kỳ vọng là nhánh mở rộng."),
    (33, "CHT & Li Chao", "4.1 4.5", "CSES-2084 CF-319C CSES-2085", "CF-1083E OJUZ-IOI16-aliens", "Xác định slope/x có đơn điệu; dùng Li Chao khi thiếu thứ tự."),
    (34, "Flow & Min-Cut", "4.2", "CSES-1694 CSES-1695 CSES-1711", "CF-1082G CSES-2130", "Dựng mạng dư, truy vết flow và giải thích cut tương ứng bài gốc."),
    (35, "Persistent Tree & nhánh chuyên sâu", "4.5 4.7", "CSES-1737 CSES-2073 CSES-1731", "CSES-2102 CSES-2105", "Path copying đúng; split/merge đảo đoạn; trie DP trước Aho/SAM."),
]

EXAMS = {
    12: ("Đánh giá nền tảng", "CSES-1083 CF-279B CSES-1633 CSES-1667 CSES-1753", "120 phút; mục tiêu 4/5 bài, giải thích ít nhất 2 bất biến."),
    24: ("Đánh giá trung cấp", "CSES-1675 CSES-1649 CSES-1688 CSES-1079 CSES-2220", "180 phút; mục tiêu 3/5 bài độc lập, upsolve toàn bộ sau thi."),
    36: ("Tổng kết & chiến thuật đội", "CSES-2134 CSES-1696 CSES-2195 CSES-1694 CSES-1737", "300 phút; chia người đọc đề, chọn 3 bài vừa sức và upsolve phần còn lại."),
}


def teaching_plan():
    """Build the only source of truth for all 36 weeks."""
    result = []
    for week, topic, modules, required, optional, outcome in LESSONS:
        result.append(dict(week=week, topic=topic, modules=modules.split(),
                           required=required.split(), optional=optional.split(),
                           outcome=outcome, kind="lesson"))
    for week, (topic, problems, outcome) in EXAMS.items():
        result.append(dict(week=week, topic=topic, modules=[], required=problems.split(),
                           optional=[], outcome=outcome, kind="review"))
    return sorted(result, key=lambda item: item["week"])


def problem_modules(problem_id):
    return [key for key, (_, _, ids) in MODULES.items() if problem_id in ids.split()]


def load_problems():
    problems = json.loads((ROOT / "data/curated_problems.json").read_text(encoding="utf-8"))
    sources = json.loads((ROOT / "data/curriculum_sources.json").read_text(encoding="utf-8"))
    for problem in problems:
        evidence = sources["problems"].get(problem["ID"], {})
        problem["Problem_Name"] = evidence.get("name", problem["Problem_Name"])
        problem["Difficulty_Rating"] = evidence.get("rating") if problem["Platform"] == "Codeforces" else None
        problem["Rating_Source"] = "Codeforces official API" if problem["Difficulty_Rating"] is not None else "Không có rating CF chính thức"
        problem["Native_Rating"] = evidence.get("native_rating")
        problem["Solved_Count"] = evidence.get("solved_count")
        problem["Verification_Status"] = evidence.get("status", "unverified")
        problem["Source_URL"] = evidence.get("source", problem["URL"])
        problem["Checked_Date"] = evidence.get("checked", "")
        problem["Editorial_URL"] = evidence.get("editorial_url", "")
        problem["Source_Note"] = evidence.get("reason", "")
    validate_problems(problems)
    return problems


def validate_problems(problems):
    ids, urls = set(), set()
    patterns = {
        "CSES": r"https://cses\.fi/problemset/task/\d+",
        "Codeforces": r"https://codeforces\.com/problemset/problem/\d+/[A-Z]\d*",
        "VNOI": r"https://oj\.vnoi\.info/problem/[a-z0-9_]+",
        "DMOJ": r"https://dmoj\.ca/problem/[a-z0-9_]+",
        "MarisaOJ": r"https://marisaoj\.com/problem/\d+",
        "OJ.UZ": r"https://oj\.uz/problem/view/[A-Za-z0-9_]+",
        "SPOJ": r"https://www\.spoj\.com/problems/[A-Z0-9_]+",
    }
    for problem in problems:
        pid, url = problem["ID"], problem["URL"].rstrip("/")
        if pid in ids or url in urls:
            raise ValueError(f"Duplicate problem ID or URL: {pid}")
        ids.add(pid)
        urls.add(url)
        if not re.fullmatch(patterns.get(problem["Platform"], r"(?!)"), url):
            raise ValueError(f"Invalid problem URL: {pid}: {url}")
        if not problem["Problem_Name"] or problem["Problem_Name"] == pid:
            raise ValueError(f"Missing problem title: {pid}")
        if problem["Tier"] not in TIERS:
            raise ValueError(f"Invalid tier: {pid}")
        if problem["Difficulty_Rating"] is not None and problem["Platform"] != "Codeforces":
            raise ValueError(f"Non-CF problem marked with official CF rating: {pid}")
        for field in ("Source_URL", "Editorial_URL"):
            if problem.get(field) and urlparse(problem[field]).scheme != "https":
                raise ValueError(f"Non-HTTPS {field}: {pid}")
    for module, (_, _, references) in MODULES.items():
        missing = set(references.split()) - ids
        if missing:
            raise ValueError(f"Missing problems for module {module}: {sorted(missing)}")
    plan = teaching_plan()
    if [week["week"] for week in plan] != list(range(1, 37)):
        raise ValueError("Teaching plan must contain weeks 1 through 36 exactly once")
    for week in plan:
        references = week["required"] + week["optional"]
        if len(references) != len(set(references)):
            raise ValueError(f"Duplicate assignment in week {week['week']}")
        if set(references) - ids or set(week["modules"]) - MODULES.keys():
            raise ValueError(f"Unknown reference in week {week['week']}")
