"""Export the five-part roadmap; retain the older curriculum renderer for reference."""

import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.curriculum import MODULES, load_problems, teaching_plan

NOTES = {
    "1.1": ("C++ cơ bản, vòng lặp, hàm và mảng.", r"Đánh giá cả thời gian lẫn bộ nhớ. `1LL*a*b` ép kiểu trước phép nhân; `long long x=a*b` vẫn có thể tràn nếu a,b là int. Không dùng số phép tính/giây như bảo đảm thời gian chạy."),
    "1.2": ("1.1", r"`pref[r]-pref[l-1]` trả lời tổng đoạn; mảng hiệu cập nhật `d[l]+=v; d[r+1]-=v` rồi lấy tổng tiền tố. Tổng hình chữ nhật dùng bù trừ bốn góc. Mảng hiệu chưa giải được truy vấn maximum trên đoạn: QMAX còn cần RMQ."),
    "1.3": ("1.1, 1.2", r"Tổng số bước của hai con trỏ tuyến tính nếu mỗi con trỏ chỉ đi một chiều. Cửa sổ đếm tổng K phụ thuộc điều kiện số không âm; số âm thường cần prefix sum + map. Two Sum trên mảng chưa sắp xếp phải lưu chỉ số gốc."),
    "1.4": ("1.1, sắp xếp", r"Tìm giá trị nhỏ nhất thỏa check bằng `mid=lo+(hi-lo)/2`. Chứng minh check đơn điệu và có nghiệm trong cận trước khi cài; Factory Machines phải chặn sớm khi tổng sản lượng đạt mục tiêu để tránh tràn."),
    "1.5": ("1.1", r"Euclid tính gcd trong O(log min(a,b)); powmod cần O(log b) phép nhân modulo. Sàng tới N tốn O(N log log N) thời gian và O(N) bộ nhớ. T-primes cần kiểm tra số chính phương có căn nguyên tố."),
    "1.6": ("1.1, 1.3", r"Stack tìm phần tử gần nhất nhỏ/lớn hơn; deque giữ ứng viên cho cực trị cửa sổ. Chọn pop khi `<` hay `<=` theo cách xử lý giá trị bằng nhau. Mỗi phần tử được push/pop tối đa một lần."),
    "1.7": ("1.1, biểu diễn đồ thị", r"Path compression + union by size đạt O(α(N)) khấu hao mỗi thao tác. Không dùng DSU thường cho xóa cạnh online. Giữ số thành phần và kích thước thành phần lớn nhất khi hợp nhất."),
    "1.8": ("1.1, 1.2", r"Viết ý nghĩa trạng thái trước vòng lặp. Balo 0/1 duyệt sức chứa giảm; balo vô hạn thường duyệt tăng. LIS dùng lower_bound cho tăng nghiêm ngặt, upper_bound cho không giảm. LCS khác longest common substring."),
    "1.9": ("1.1, queue/stack", r"DFS/BFS chạy O(V+E) với danh sách kề; BFS cho đường đi ít cạnh nhất. Topo chỉ áp dụng DAG; kiểm tra số đỉnh được lấy khỏi hàng đợi. Đồ thị dài có thể làm DFS đệ quy tràn stack."),
    "1.10": ("1.1, xâu và vector", r"Prefix function pi[i] là độ dài border dài nhất của s[0..i]. KMP lùi bằng pi[j-1], không quay lại quét văn bản. Prefix của MarisaOJ là bài tiền tố chuỗi dùng trie/sắp xếp, không phải prefix sum."),
    "1.11": ("1.9, cây và logarit", r"`up[v][j]=up[up[v][j-1]][j-1]`. Cân bằng độ sâu trước, rồi nâng đồng thời từ bit cao xuống. Khoảng cách bằng depth[u]+depth[v]-2*depth[lca]. Tiền xử lý O(N log N), truy vấn O(log N)."),
    "2.1": ("1.7, 1.9, priority_queue", r"Dijkstra dùng khi cạnh không âm; bỏ bản ghi heap đã cũ. Floyd chạy O(V³), Kruskal O(E log E). MST không phải bài đường đi ngắn nhất. Road Reparation phải kiểm tra đủ N-1 cạnh."),
    "2.2": ("1.9", r"Với DFS vô hướng, cạnh cây (u,v) là cầu khi low[v]>tin[u]. Đỉnh khớp gốc có quy tắc riêng. SCC dùng ngăn xếp/đồ thị đảo; đồ thị nén luôn là DAG. Flight Routes Check có thể giải bằng hai lượt DFS, chưa bắt buộc cài SCC."),
    "2.3": ("1.2, đệ quy và phép gộp kết hợp", r"Segment tree cần phép gộp và identity đúng. Lazy tag phải hợp thành theo đúng thứ tự: set mới ghi đè add cũ; add sau set sửa giá trị được set. QMAX cập nhật offline rồi RMQ; QMAX2 có cập nhật/truy vấn xen kẽ."),
    "2.4": ("1.2, thao tác bit", r"Fenwick dùng `i += i&-i` khi cập nhật và `i -= i&-i` khi lấy prefix; tránh index 0 trong vòng cập nhật. KQUERY đếm phần tử >k bằng sắp xếp truy vấn giảm theo k và kích hoạt vị trí bằng BIT."),
    "2.5": ("1.9, 1.11, 2.3 hoặc 2.4", r"Euler entry order ánh xạ cây con thành đoạn liên tiếp. Với tổng khoảng cách, chuyển gốc u→v dùng ans[v]=ans[u]+N-2*size[v]. Phân biệt Euler entry order và Euler walk dài 2N-1 dùng cho LCA/RMQ."),
    "2.6": ("2.5, map/set", r"Small-to-large bằng set/map cân bằng thường O(N log²N); sack với mảng đếm phù hợp đạt O(N log N). Giữ con nặng, thêm các con nhẹ, xử lý đáp án rồi xóa nếu không keep. CSES Distinct Colors cũng có lời giải offline BIT."),
    "2.7": ("1.5, 1.8", r"Fermat: a^(p-2) là nghịch đảo khi p nguyên tố và a không chia hết p. Factorial/inverse factorial trực tiếp cần n<p; nếu n≥p phải dùng phương pháp khác. Bao hàm loại trừ cần xác định rõ tập bị loại."),
    "2.8": ("1.8, bitmask, 2.7", r"Digit DP thường có pos/tight/started và trạng thái điều kiện; đếm [L,R] bằng F(R)-F(L-1). Removal Game là DP đoạn/minimax, Elevator Rides là bitmask; SOS DP tổng trên tập con là một kỹ thuật khác."),
    "2.9": ("1.1, tọa độ nguyên", r"Cross((b-a),(c-a)) xác định hướng; xét riêng thẳng hàng và bounding box. Shoelace cho hai lần diện tích. Quét giao điểm xử lý sự kiện cùng tọa độ nhất quán. Dùng __int128 nếu tích tọa độ vượt long long."),
    "2.10": ("1.4, sinh tập con", r"Chia N≈40 thành hai nửa, sinh tổng rồi binary search/two pointers. Khi đếm số cách phải giữ tần suất của các tổng trùng. Bộ nhớ O(2^(N/2)); thời gian thường O(N·2^(N/2))."),
    "3.1": ("2.4, truy vấn offline", r"Mo sắp xếp theo block của L và R đổi chiều luân phiên; add/remove duy trì đáp án. B≈√N phù hợp N,Q cùng cỡ; điều chỉnh khi lệch nhiều. Mo on tree cần Euler walk hai lần và xử lý LCA riêng."),
    "3.2": ("1.11, 2.3, 2.5", r"HLD chọn con có subtree lớn nhất làm cạnh nặng; đường đi cắt O(log N) chuỗi, truy vấn với segment tree thường O(log²N). Centroid chia cây thành phần ≤N/2; đếm các cặp giữa những nhánh khác nhau trước khi gộp."),
    "3.3": ("1.8, 2.8", r"D&C tối ưu dp[t][i]=min_j(dp[t-1][j]+cost(j,i)) khi opt[t][i] không giảm theo i. Knuth cho DP đoạn cần điều kiện mạnh hơn và quan hệ opt[l][r-1]≤opt[l][r]≤opt[l+1][r]. Chứng minh trước khi dùng template."),
    "3.4": ("1.9", r"Kuhn dùng đường tăng O(VE); Hopcroft–Karp O(E√V). Định lý König áp dụng đồ thị hai phía. School Dance là matching không trọng số; Task Assignment là nhánh matching có trọng số."),
    "3.5": ("2.2, 3.2", r"Block-cut tree có nút khối song liên thông và nút đỉnh khớp, khác bridge tree. Mỗi cạnh thuộc một khối; một đỉnh khớp có thể thuộc nhiều khối. Chuyên đề tự chọn sau lịch 36 tuần."),
    "3.6": ("1.5, 1.8, 2.7", r"Lũy thừa ma trận S×S chạy O(S³ log K). Đếm cặp coprime bằng tổng μ(d)·C(cnt[d],2). Kỳ vọng tuyến tính áp dụng không cần độc lập; đó là nhánh luyện thêm, không bắt buộc học cả ba trong một tuần."),
    "3.7": ("2.9, sắp xếp", r"Monotone chain dựng convex hull O(N log N); quyết định giữ/xóa điểm thẳng hàng theo đề. Rotating calipers và Minkowski sum học sau. Minimum Euclidean Distance là bài chia để trị/đường quét, không phải bài áp dụng hull trực tiếp."),
    "3.8": ("1.8, bitwise XOR", r"Nim thường thua khi XOR=0; Nim misère xử lý riêng khi mọi đống có kích thước 1. Grundy dùng mex của trạng thái kế tiếp cho trò chơi vô tư hữu hạn không chu trình; tổng các game độc lập ghép bằng XOR."),
    "3.9": ("1.4, 2.4", r"Parallel binary search gom các câu hỏi theo mid rồi phát lại sự kiện bằng BIT/DSU; độ phức tạp gồm chi phí cấu trúc dữ liệu ở mỗi vòng. Tam phân cần hàm đơn đỉnh; miền nguyên phải kiểm tra các điểm cuối. Hai kỹ thuật này học độc lập."),
    "4.1": ("3.3, 2.9", r"CHT chuyển DP tuyến tính thành truy vấn đường thẳng. CHT deque cần điều kiện thứ tự slope và x; Li Chao dùng khi x không theo thứ tự. Aliens trick thêm phạt λ rồi tìm λ, cần chứng minh tính lồi/đơn điệu và cách phá hòa theo số nhóm."),
    "4.2": ("1.9, 2.1", r"Dinic dùng level graph và blocking flow; cài cạnh ngược theo index, long long cho capacity. MCMF với Dijkstra cần reduced cost hợp lệ và thế đỉnh khởi tạo đúng khi có chi phí âm. Min-cut closure quy đổi lợi ích/chi phí thành capacity."),
    "4.3": ("2.2", r"Mệnh đề (a∨b) tạo ¬a→b và ¬b→a. Vô nghiệm khi x và ¬x cùng SCC; thứ tự SCC dùng dựng nghiệm phụ thuộc cách đánh số của thuật toán. Luôn kiểm tra lại mọi mệnh đề với nghiệm thu được."),
    "4.4": ("1.5, 2.7, số học 64-bit", r"Miller–Rabin cần bộ base đủ cho miền số; Pollard–Rho là thuật toán ngẫu nhiên với thời gian kỳ vọng, cần retry. CRT với modulo không nguyên tố cùng nhau cần phần dư tương thích modulo gcd. Next Prime luyện kiểm tra nguyên tố; CRT là nhánh lý thuyết bổ sung."),
    "4.5": ("2.3, 2.4, 4.1", r"Persistent segment tree tạo O(log N) nút cho mỗi point update. Treap có split/merge và lazy reversal; độ phức tạp kỳ vọng O(log N). KQUERY hỏi số phần tử >k; bài kth đòi hỏi truy vấn khác trên hai phiên bản đếm."),
    "4.6": ("3.2, 4.5, splay tree", r"Link-cut tree duy trì các preferred path bằng splay; push lazy reverse trước rotate. `access`/`makeroot` không phải Euler tour cố định. Stern–Brocot là chủ đề phân số độc lập, không phải kiến thức tiên quyết của LCT."),
    "4.7": ("1.10, 1.8", r"Word Combinations dùng trie + DP làm bước đệm; Aho–Corasick xử lý nhiều mẫu với failure links. Suffix array+LCP và SAM đều có thể đếm substring, với cấu trúc trạng thái khác nhau. SAM dùng len/link và clone, cần kiểm tra reset trạng thái khi mở rộng."),
    "4.8": ("1.4, 1.9, chứng minh quy nạp", r"Interactive phải flush sau câu hỏi, tuân thủ giới hạn và dừng khi judge báo lỗi. Constructive cần chứng minh cấu hình thỏa mọi ràng buộc. Đây là dạng bài xuyên nhiều mức độ, không mặc định là CF 2400+."),
}


def problem_link(problem, *, detailed=False):
    text = f"[{problem['ID']} — {problem['Problem_Name']}]({problem['URL']})"
    if detailed:
        rating = problem["Difficulty_Rating"]
        if rating is not None:
            text += f" · CF {rating}"
        if problem["Native_Rating"] is not None:
            text += f" · {problem['Platform']} rating {problem['Native_Rating']} (thang riêng)"
        if problem["Verification_Status"] == "unverified":
            text += " · chưa xác minh trực tiếp"
        elif problem["Verification_Status"] == "indexed_official_page":
            text += " · đối chiếu bản lập chỉ mục trang chính thức"
    return text


def build_legacy_notion_markdown(problems=None):
    problems = load_problems() if problems is None else problems
    lookup = {p["ID"]: p for p in problems}
    counts = Counter(p["Platform"] for p in problems)
    plan = teaching_plan()
    required = {pid for week in plan if week["kind"] == "lesson" for pid in week["required"]}
    checked = max(p["Checked_Date"] for p in problems)
    parts = [f"""# Lộ trình Competitive Programming — Học và dạy

{len(problems)} bài chọn lọc · {len(MODULES)} module · 36 tuần · nguồn đối chiếu ngày {checked}.

Tài liệu dành cho tự học, thiết kế bài giảng và luyện đội tuyển. Thứ tự module mô tả kiến thức tiên quyết; độ khó thực tế trải rộng trong mỗi module. Rating chính thức chỉ ghi khi lấy từ Codeforces API. Rating MarisaOJ thuộc thang riêng. Không quy đổi rating giữa các OJ và không suy ra giải thưởng từ rating.

**Ghi chú và bài mẫu theo chuyên đề:** mở [roadmap kiến thức](CP_Knowledge_Roadmap.md) để học 95 chuyên đề có bảng note và 3 bài mẫu/chuyên đề, hoặc dùng [sổ học tập Excel](CP_Learning_Notes.xlsx) để ghi tiến độ.

## Cách dùng

1. Nếu mới bắt đầu, học Tier 1 theo lịch tuần. Nếu đã thành thạo, dùng tuần 12 làm kiểm tra để quyết định phần cần ôn.
2. Mỗi tuần ưu tiên bài **bắt buộc**, sau đó mới làm bài **mở rộng**. Lịch có {len(required)} bài bắt buộc khác nhau; danh mục còn có bài tự chọn để học tiếp.
3. Gợi ý thời lượng: 8–12 giờ/tuần ở nền tảng, 12–18 giờ/tuần khi nâng cao. Đây là khung để điều chỉnh; có thể chia một tuần thành hai nếu chưa đạt tiêu chí đầu ra.
4. Tier 4 gồm các nhánh chuyên sâu để học tiếp ngoài 36 tuần. Interactive/constructive xuất hiện ở nhiều mức độ; có thể học sớm khi đủ kiến thức tiên quyết.
5. Mở `master_curated_problems.xlsx`: `Teaching_Syllabus` là lịch học, `Weekly_Problems` có link từng bài, `Practice_Log` ghi kết quả. Tiến độ Excel được giữ theo ID khi sinh lại file.

## Phương pháp học và dạy

- **Trước khi code:** tóm tắt đề, xem giới hạn, làm tay ví dụ nhỏ và chọn bất biến/trạng thái cần giữ.
- **Dạy theo bốn bước:** ví dụ trực quan → brute force đúng → nhận xét để tối ưu → cài đặt và kiểm tra biên. Dùng phản ví dụ để học sinh tự thấy điều kiện của thuật toán.
- **Khi bế tắc:** sau khoảng 30–45 phút chưa tiến triển, đọc một gợi ý. Nếu đọc editorial, đóng lại rồi tự viết lời giải và code; ghi trạng thái `Upsolved`.
- **Sau AC:** ghi nhận xét mấu chốt, độ phức tạp, lỗi đã gặp và mức hỗ trợ. Ôn sau 2/7/21 ngày là gợi ý, có thể điều chỉnh theo mức quên.
- **Hoàn thành tuần:** làm được bài bắt buộc, giải thích được tiêu chí đầu ra, tự tái hiện ít nhất một lời giải sau vài ngày. Chưa đạt thì ôn và giảm bài mở rộng.
- **Kiểm tra hồi quy thuật toán:** với cấu trúc khó, viết brute force nhỏ và sinh test có seed cố định; giữ input gây sai để sửa. Test biên gồm N=1, giá trị bằng nhau, số âm, tràn số, đa cạnh, đồ thị rời và cây dạng đường.

## Nguồn và ý nghĩa dữ liệu

- [CSES Problem Set](https://cses.fi/problemset/): đối chiếu mã, tên bài và số lượt giải từ chỉ mục chính thức.
- [Codeforces problemset API](https://codeforces.com/api/problemset.problems): tên, rating và solvedCount theo snapshot. [Tài liệu API](https://codeforces.com/apiHelp) mô tả nguồn này.
- [VNOJ](https://oj.vnoi.info/problems/), [oj.uz](https://oj.uz/problems), [DMOJ](https://dmoj.ca/problems/), [MarisaOJ](https://marisaoj.com/problems), [SPOJ](https://www.spoj.com/problems/): liên kết tới từng đề trong các module.
- [A2OJ ladders](https://earthshakira.github.io/a2oj-clientside/server/Ladders.html) là nguồn xếp bài Codeforces theo lộ trình; bài vẫn được tính một lần dưới platform Codeforces.
- [VNOI Wiki](https://wiki.vnoi.info/) và [Codeforces EDU](https://codeforces.com/edu/courses) là tài liệu bổ sung, không mặc định là editorial của mọi bài.

Phân bố: {', '.join(f'{platform}: {count}' for platform, count in sorted(counts.items()))}.

`Sources` trong Excel ghi nguồn, ngày và trạng thái đối chiếu từng bài. `official_api`/`official_index` xác nhận metadata qua nguồn chính thức; `official_page` xác nhận tên/trang đề; `indexed_official_page` đối chiếu bản lập chỉ mục khi truy cập trực tiếp bị chặn. `unverified` nghĩa là chưa kiểm tra trực tiếp được. HTTP 403/timeout không đủ để kết luận link hỏng. Chỉ cung cấp link editorial đã quan sát được; không suy diễn số lượt giải hay sự tồn tại của lời giải.

## Bản đồ module
"""]
    for tier, name in [(1, "Nền tảng"), (2, "Trung cấp"), (3, "Nâng cao"), (4, "Chuyên sâu và tự chọn")]:
        parts.append(f"\n## Tier {tier} — {name}\n")
        for key, (topic, objective, ids) in MODULES.items():
            if int(key[0]) != tier:
                continue
            prerequisites, theory = NOTES[key]
            weeks = [str(w["week"]) for w in plan if key in w["modules"]]
            parts.append(f"\n### Module {key}: {topic}\n\n- [ ] **Mục tiêu:** {objective}\n- **Tiên quyết:** {prerequisites}\n- **Trọng tâm và bẫy:** {theory}\n- **Lịch:** {'tuần ' + ', '.join(weeks) if weeks else 'tự chọn sau khi đủ kiến thức tiên quyết'}.\n\nBài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:\n")
            for pid in ids.split():
                parts.append(f"\n- [ ] {problem_link(lookup[pid], detailed=True)}")
            parts.append("\n")
    parts.append("\n## Lịch giảng dạy và luyện tập 36 tuần\n\nTuần 12, 24 và 36 là **bài kiểm tra ôn tập**, dùng lại bài đã học. Nếu còn nhớ lời giải, thay bằng bài mở rộng cùng module có độ khó phù hợp. Kết quả kiểm tra không đo tương đương một kỳ thi hay bảo đảm rating.\n\n| Tuần | Chuyên đề | Bắt buộc / ôn tập | Mở rộng | Tiêu chí đầu ra |\n| :---: | :--- | :--- | :--- | :--- |\n")
    for week in plan:
        required_links = "<br>".join(problem_link(lookup[pid]) for pid in week["required"])
        optional_links = "<br>".join(problem_link(lookup[pid]) for pid in week["optional"]) or "—"
        parts.append(f"| {week['week']:02d} | {week['topic']} | {required_links} | {optional_links} | {week['outcome']} |\n")
    extras = [p for p in problems if not p["Modules"]]
    if extras:
        parts.append("\n## Bài bổ sung ngoài module\n")
        for p in extras:
            parts.append(f"\n- [ ] {problem_link(p, detailed=True)} — {p['Key_Techniques']}")
        parts.append("\n")
    unverified = [p for p in problems if p["Verification_Status"] == "unverified"]
    parts.append("\n## Ghi chú rà soát danh mục\n\nĐã thay link MarisaOJ dạng slug chưa xác định bằng bài có mã số; gộp bài A2OJ về Codeforces để tránh đếm trùng; sửa KQUERY thành đếm số phần tử >k trong đoạn. Loại các mục chưa xác định được đề cụ thể như `timkiemnhiphan`, `voi14_pnumber`, `lca`, `voi21_rmat`, `voi20_bus`, `CEOI19_cloud`; không kết luận rằng các bài gốc không tồn tại. Word Combinations dùng mã CSES 1731. COT2 dùng trang gốc SPOJ thay cho mirror VNOJ trả HTTP 404.\n")
    if unverified:
        parts.append("\nCác mục còn cần kiểm tra bằng trình duyệt do nguồn chặn truy cập hoặc lỗi kết nối:\n")
        for p in unverified:
            parts.append(f"\n- {problem_link(p)} — {p['Source_Note']}")
        parts.append("\n")
    parts.append("""
## Import vào Notion

1. Import `CP_Roadmap_Notion.md` bằng Markdown để có tài liệu học. Checkbox, heading và bảng dùng Markdown tiêu chuẩn; cách hiển thị có thể cần chỉnh sau import.
2. Import `master_curated_problems.csv` bằng CSV để có database bài tập; đặt `Problem_Name` làm cột tiêu đề, `URL`/`Editorial_URL` thành URL, `Status` thành Select.
3. Các cột `Status`, `Attempt_Date`, `Minutes`, `Hints_Used`, `Takeaway`, `Next_Review` dùng ghi kết quả. Bộ sinh chỉ bảo toàn tiến độ trong workbook Excel cục bộ; CSV mới là bản danh mục ban đầu, không tự đồng bộ tiến độ Notion.
4. `Full_Master_Library` trong Excel là thư viện gốc được sao chép để tra cứu, chưa được xác minh như danh mục chọn lọc.

Sinh lại tài liệu bằng `python scripts/generate_curriculum_and_sheets.py`. Cập nhật nguồn trước khi sinh bằng `python scripts/refresh_curriculum_sources.py`. Không cần truy cập mạng để sinh lại từ snapshot đã lưu.
""")
    return "".join(parts)


def build_notion_markdown(problems=None):
    """Use the edited roadmap directly, including any checked learning items."""
    return (ROOT / "CP_Knowledge_Roadmap.md").read_text(encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    path = ROOT / "CP_Roadmap_Notion.md"
    path.write_text(build_notion_markdown(), encoding="utf-8")
    print(f"Generated {path}")
