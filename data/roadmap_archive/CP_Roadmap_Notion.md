# Lộ trình Competitive Programming — Học và dạy

177 bài chọn lọc · 38 module · 36 tuần · nguồn đối chiếu ngày 2026-10-19.

Tài liệu dành cho tự học, thiết kế bài giảng và luyện đội tuyển. Thứ tự module mô tả kiến thức tiên quyết; độ khó thực tế trải rộng trong mỗi module. Rating chính thức chỉ ghi khi lấy từ Codeforces API. Rating MarisaOJ thuộc thang riêng. Không quy đổi rating giữa các OJ và không suy ra giải thưởng từ rating.

**Ghi chú và bài mẫu theo chuyên đề:** mở [roadmap kiến thức](../../CP_Knowledge_Roadmap.md) để học 95 chuyên đề có bảng note và 3 bài mẫu/chuyên đề, hoặc dùng [sổ học tập Excel](../../CP_Learning_Notes.xlsx) để ghi tiến độ.

## Cách dùng

1. Nếu mới bắt đầu, học Tier 1 theo lịch tuần. Nếu đã thành thạo, dùng tuần 12 làm kiểm tra để quyết định phần cần ôn.
2. Mỗi tuần ưu tiên bài **bắt buộc**, sau đó mới làm bài **mở rộng**. Lịch có 111 bài bắt buộc khác nhau; danh mục còn có bài tự chọn để học tiếp.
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

Phân bố: CSES: 111, Codeforces: 52, DMOJ: 3, MarisaOJ: 2, OJ.UZ: 2, SPOJ: 1, VNOI: 6.

`Sources` trong Excel ghi nguồn, ngày và trạng thái đối chiếu từng bài. `official_api`/`official_index` xác nhận metadata qua nguồn chính thức; `official_page` xác nhận tên/trang đề; `indexed_official_page` đối chiếu bản lập chỉ mục khi truy cập trực tiếp bị chặn. `unverified` nghĩa là chưa kiểm tra trực tiếp được. HTTP 403/timeout không đủ để kết luận link hỏng. Chỉ cung cấp link editorial đã quan sát được; không suy diễn số lượt giải hay sự tồn tại của lời giải.

## Bản đồ module

## Tier 1 — Nền tảng

### Module 1.1: C++ & STL

- [ ] **Mục tiêu:** Đọc giới hạn, chọn kiểu số, dùng STL và phân tích thời gian/bộ nhớ.
- **Tiên quyết:** C++ cơ bản, vòng lặp, hàm và mảng.
- **Trọng tâm và bẫy:** Đánh giá cả thời gian lẫn bộ nhớ. `1LL*a*b` ép kiểu trước phép nhân; `long long x=a*b` vẫn có thể tràn nếu a,b là int. Không dùng số phép tính/giây như bảo đảm thời gian chạy.
- **Lịch:** tuần 1.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CF-4A — Watermelon](https://codeforces.com/problemset/problem/4/A) · CF 800
- [ ] [CF-231A — Team](https://codeforces.com/problemset/problem/231/A) · CF 800
- [ ] [CF-158A — Next Round](https://codeforces.com/problemset/problem/158/A) · CF 800
- [ ] [CSES-1068 — Weird Algorithm](https://cses.fi/problemset/task/1068)
- [ ] [CSES-1083 — Missing Number](https://cses.fi/problemset/task/1083)
- [ ] [CSES-1069 — Repetitions](https://cses.fi/problemset/task/1069)

### Module 1.2: Prefix Sum & Difference Array

- [ ] **Mục tiêu:** Tổng đoạn 1D/2D, mảng hiệu; phân biệt cập nhật offline và truy vấn online.
- **Tiên quyết:** 1.1
- **Trọng tâm và bẫy:** `pref[r]-pref[l-1]` trả lời tổng đoạn; mảng hiệu cập nhật `d[l]+=v; d[r+1]-=v` rồi lấy tổng tiền tố. Tổng hình chữ nhật dùng bù trừ bốn góc. Mảng hiệu chưa giải được truy vấn maximum trên đoạn: QMAX còn cần RMQ.
- **Lịch:** tuần 2.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1646 — Static Range Sum Queries](https://cses.fi/problemset/task/1646)
- [ ] [DMOJ-dmopc14c2p4 — DMOPC '14 Contest 2 P4 - Deforestation](https://dmoj.ca/problem/dmopc14c2p4) · đối chiếu bản lập chỉ mục trang chính thức
- [ ] [CSES-1652 — Forest Queries](https://cses.fi/problemset/task/1652)
- [ ] [CF-433B — Kuriyama Mirai's Stones](https://codeforces.com/problemset/problem/433/B) · CF 1200
- [ ] [CF-1398C — Good Subarrays](https://codeforces.com/problemset/problem/1398/C) · CF 1600
- [ ] [CSES-1662 — Subarray Divisibility](https://cses.fi/problemset/task/1662)

### Module 1.3: Two Pointers & Sliding Window

- [ ] **Mục tiêu:** Chứng minh con trỏ đơn điệu; tổng cửa sổ trượt cần điều kiện không âm.
- **Tiên quyết:** 1.1, 1.2
- **Trọng tâm và bẫy:** Tổng số bước của hai con trỏ tuyến tính nếu mỗi con trỏ chỉ đi một chiều. Cửa sổ đếm tổng K phụ thuộc điều kiện số không âm; số âm thường cần prefix sum + map. Two Sum trên mảng chưa sắp xếp phải lưu chỉ số gốc.
- **Lịch:** tuần 3.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CF-381A — Sereja and Dima](https://codeforces.com/problemset/problem/381/A) · CF 800
- [ ] [CSES-1640 — Sum of Two Values](https://cses.fi/problemset/task/1640)
- [ ] [CF-279B — Books](https://codeforces.com/problemset/problem/279/B) · CF 1400
- [ ] [CSES-1660 — Subarray Sums I](https://cses.fi/problemset/task/1660)
- [ ] [CSES-1141 — Playlist](https://cses.fi/problemset/task/1141)
- [ ] [CF-676C — Vasya and String](https://codeforces.com/problemset/problem/676/C) · CF 1500

### Module 1.4: Binary Search

- [ ] **Mục tiêu:** Viết hàm kiểm tra đơn điệu, xác định cận và tránh tràn số.
- **Tiên quyết:** 1.1, sắp xếp
- **Trọng tâm và bẫy:** Tìm giá trị nhỏ nhất thỏa check bằng `mid=lo+(hi-lo)/2`. Chứng minh check đơn điệu và có nghiệm trong cận trước khi cài; Factory Machines phải chặn sớm khi tổng sản lượng đạt mục tiêu để tránh tràn.
- **Lịch:** tuần 4.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CF-706B — Interesting drink](https://codeforces.com/problemset/problem/706/B) · CF 1100
- [ ] [CSES-1620 — Factory Machines](https://cses.fi/problemset/task/1620)
- [ ] [CSES-1085 — Array Division](https://cses.fi/problemset/task/1085)
- [ ] [CF-1201C — Maximum Median](https://codeforces.com/problemset/problem/1201/C) · CF 1400
- [ ] [CF-1118D2 — Coffee and Coursework (Hard Version)](https://codeforces.com/problemset/problem/1118/D2) · CF 1700

### Module 1.5: Number Theory

- [ ] **Mục tiêu:** GCD, sàng nguyên tố, phân tích thừa số và lũy thừa modulo.
- **Tiên quyết:** 1.1
- **Trọng tâm và bẫy:** Euclid tính gcd trong O(log min(a,b)); powmod cần O(log b) phép nhân modulo. Sàng tới N tốn O(N log log N) thời gian và O(N) bộ nhớ. T-primes cần kiểm tra số chính phương có căn nguyên tố.
- **Lịch:** tuần 6.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1095 — Exponentiation](https://cses.fi/problemset/task/1095)
- [ ] [CSES-1713 — Counting Divisors](https://cses.fi/problemset/task/1713)
- [ ] [CF-230B — T-primes](https://codeforces.com/problemset/problem/230/B) · CF 1300
- [ ] [CSES-1081 — Common Divisors](https://cses.fi/problemset/task/1081)
- [ ] [CSES-1712 — Exponentiation II](https://cses.fi/problemset/task/1712)

### Module 1.6: Monotonic Stack & Deque

- [ ] **Mục tiêu:** Giải thích mỗi phần tử được thêm/xóa tối đa một lần.
- **Tiên quyết:** 1.1, 1.3
- **Trọng tâm và bẫy:** Stack tìm phần tử gần nhất nhỏ/lớn hơn; deque giữ ứng viên cho cực trị cửa sổ. Chọn pop khi `<` hay `<=` theo cách xử lý giá trị bằng nhau. Mỗi phần tử được push/pop tối đa một lần.
- **Lịch:** tuần 5.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1645 — Nearest Smaller Values](https://cses.fi/problemset/task/1645)
- [ ] [VNOI-c11pairs — Đếm cặp](https://oj.vnoi.info/problem/c11pairs)
- [ ] [CSES-1644 — Maximum Subarray Sum II](https://cses.fi/problemset/task/1644)
- [ ] [CF-817D — Imbalanced Array](https://codeforces.com/problemset/problem/817/D) · CF 1900

### Module 1.7: Disjoint Set Union

- [ ] **Mục tiêu:** Nén đường, union by size; phân biệt DSU với DSU on tree.
- **Tiên quyết:** 1.1, biểu diễn đồ thị
- **Trọng tâm và bẫy:** Path compression + union by size đạt O(α(N)) khấu hao mỗi thao tác. Không dùng DSU thường cho xóa cạnh online. Giữ số thành phần và kích thước thành phần lớn nhất khi hợp nhất.
- **Lịch:** tuần 8, 14.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [VNOI-ioibin — Các thùng nước](https://oj.vnoi.info/problem/ioibin)
- [ ] [CSES-1676 — Road Construction](https://cses.fi/problemset/task/1676)
- [ ] [CF-25D — Roads not only in Berland](https://codeforces.com/problemset/problem/25/D) · CF 1900
- [ ] [CSES-1666 — Building Roads](https://cses.fi/problemset/task/1666)

### Module 1.8: Basic DP

- [ ] **Mục tiêu:** Xác định trạng thái, chuyển trạng thái, điều kiện đầu và truy vết.
- **Tiên quyết:** 1.1, 1.2
- **Trọng tâm và bẫy:** Viết ý nghĩa trạng thái trước vòng lặp. Balo 0/1 duyệt sức chứa giảm; balo vô hạn thường duyệt tăng. LIS dùng lower_bound cho tăng nghiêm ngặt, upper_bound cho không giảm. LCS khác longest common substring.
- **Lịch:** tuần 9, 10.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1633 — Dice Combinations](https://cses.fi/problemset/task/1633)
- [ ] [CSES-1634 — Minimizing Coins](https://cses.fi/problemset/task/1634)
- [ ] [CSES-1158 — Book Shop](https://cses.fi/problemset/task/1158)
- [ ] [CSES-1145 — Increasing Subsequence](https://cses.fi/problemset/task/1145)
- [ ] [VNOI-qbstr — Xâu con chung dài nhất](https://oj.vnoi.info/problem/qbstr)
- [ ] [CSES-1638 — Grid Paths I](https://cses.fi/problemset/task/1638)
- [ ] [CSES-1639 — Edit Distance](https://cses.fi/problemset/task/1639)

### Module 1.9: DFS, BFS & DAG

- [ ] **Mục tiêu:** Duyệt đủ thành phần, truy vết đường đi và kiểm tra chu trình trước topo.
- **Tiên quyết:** 1.1, queue/stack
- **Trọng tâm và bẫy:** DFS/BFS chạy O(V+E) với danh sách kề; BFS cho đường đi ít cạnh nhất. Topo chỉ áp dụng DAG; kiểm tra số đỉnh được lấy khỏi hàng đợi. Đồ thị dài có thể làm DFS đệ quy tràn stack.
- **Lịch:** tuần 7, 8.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1192 — Counting Rooms](https://cses.fi/problemset/task/1192)
- [ ] [CSES-1667 — Message Route](https://cses.fi/problemset/task/1667)
- [ ] [CSES-1193 — Labyrinth](https://cses.fi/problemset/task/1193)
- [ ] [CSES-1668 — Building Teams](https://cses.fi/problemset/task/1668)
- [ ] [CSES-1679 — Course Schedule](https://cses.fi/problemset/task/1679)
- [ ] [CSES-1680 — Longest Flight Route](https://cses.fi/problemset/task/1680)
- [ ] [CSES-1681 — Game Routes](https://cses.fi/problemset/task/1681)
- [ ] [CF-500A — New Year Transportation](https://codeforces.com/problemset/problem/500/A) · CF 1000

### Module 1.10: Basic String

- [ ] **Mục tiêu:** Prefix function/KMP, trie; phân biệt tiền tố với mảng tổng tiền tố.
- **Tiên quyết:** 1.1, xâu và vector
- **Trọng tâm và bẫy:** Prefix function pi[i] là độ dài border dài nhất của s[0..i]. KMP lùi bằng pi[j-1], không quay lại quét văn bản. Prefix của MarisaOJ là bài tiền tố chuỗi dùng trie/sắp xếp, không phải prefix sum.
- **Lịch:** tuần 11.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1753 — String Matching](https://cses.fi/problemset/task/1753)
- [ ] [CSES-1732 — Finding Borders](https://cses.fi/problemset/task/1732)
- [ ] [CSES-1733 — Finding Periods](https://cses.fi/problemset/task/1733)
- [ ] [MARISA-237 — Prefix](https://marisaoj.com/problem/237) · MarisaOJ rating 1200 (thang riêng) · đối chiếu bản lập chỉ mục trang chính thức
- [ ] [CF-1200E — Compress Words](https://codeforces.com/problemset/problem/1200/E) · CF 2000

### Module 1.11: Binary Lifting & LCA

- [ ] **Mục tiêu:** Tiền xử lý tổ tiên, độ sâu; kiểm tra gốc và bước nhảy vượt cây.
- **Tiên quyết:** 1.9, cây và logarit
- **Trọng tâm và bẫy:** `up[v][j]=up[up[v][j-1]][j-1]`. Cân bằng độ sâu trước, rồi nâng đồng thời từ bit cao xuống. Khoảng cách bằng depth[u]+depth[v]-2*depth[lca]. Tiền xử lý O(N log N), truy vấn O(log N).
- **Lịch:** tuần 19.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1687 — Company Queries I](https://cses.fi/problemset/task/1687)
- [ ] [CSES-1688 — Company Queries II](https://cses.fi/problemset/task/1688)
- [ ] [CSES-1135 — Distance Queries](https://cses.fi/problemset/task/1135)
- [ ] [CSES-1136 — Counting Paths](https://cses.fi/problemset/task/1136)

## Tier 2 — Trung cấp

### Module 2.1: Shortest Path & MST

- [ ] **Mục tiêu:** Dijkstra cần trọng số không âm; Kruskal dùng DSU; kiểm tra liên thông.
- **Tiên quyết:** 1.7, 1.9, priority_queue
- **Trọng tâm và bẫy:** Dijkstra dùng khi cạnh không âm; bỏ bản ghi heap đã cũ. Floyd chạy O(V³), Kruskal O(E log E). MST không phải bài đường đi ngắn nhất. Road Reparation phải kiểm tra đủ N-1 cạnh.
- **Lịch:** tuần 13, 14.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1671 — Shortest Routes I](https://cses.fi/problemset/task/1671)
- [ ] [CSES-1672 — Shortest Routes II](https://cses.fi/problemset/task/1672)
- [ ] [CF-20C — Dijkstra?](https://codeforces.com/problemset/problem/20/C) · CF 1900
- [ ] [CSES-1195 — Flight Discount](https://cses.fi/problemset/task/1195)
- [ ] [CSES-1675 — Road Reparation](https://cses.fi/problemset/task/1675)

### Module 2.2: SCC, Bridges & Articulation

- [ ] **Mục tiêu:** Low-link, SCC condensation; cạnh cha cần nhận diện bằng ID khi có đa cạnh.
- **Tiên quyết:** 1.9
- **Trọng tâm và bẫy:** Với DFS vô hướng, cạnh cây (u,v) là cầu khi low[v]>tin[u]. Đỉnh khớp gốc có quy tắc riêng. SCC dùng ngăn xếp/đồ thị đảo; đồ thị nén luôn là DAG. Flight Routes Check có thể giải bằng hai lượt DFS, chưa bắt buộc cài SCC.
- **Lịch:** tuần 15.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1682 — Flight Routes Check](https://cses.fi/problemset/task/1682)
- [ ] [CSES-1683 — Planets and Kingdoms](https://cses.fi/problemset/task/1683)
- [ ] [CF-427C — Checkposts](https://codeforces.com/problemset/problem/427/C) · CF 1700
- [ ] [CF-118E — Bertown roads](https://codeforces.com/problemset/problem/118/E) · CF 2000
- [ ] [CSES-2076 — Necessary Roads](https://cses.fi/problemset/task/2076)
- [ ] [CSES-2077 — Necessary Cities](https://cses.fi/problemset/task/2077)

### Module 2.3: Segment Tree & Lazy Propagation

- [ ] **Mục tiêu:** Xác định phép gộp và phần tử trung hòa; thứ tự hợp thành nhãn add/set.
- **Tiên quyết:** 1.2, đệ quy và phép gộp kết hợp
- **Trọng tâm và bẫy:** Segment tree cần phép gộp và identity đúng. Lazy tag phải hợp thành theo đúng thứ tự: set mới ghi đè add cũ; add sau set sửa giá trị được set. QMAX cập nhật offline rồi RMQ; QMAX2 có cập nhật/truy vấn xen kẽ.
- **Lịch:** tuần 16, 17.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1649 — Dynamic Range Minimum Queries](https://cses.fi/problemset/task/1649)
- [ ] [CF-339D — Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D) · CF 1700
- [ ] [CSES-1143 — Hotel Queries](https://cses.fi/problemset/task/1143)
- [ ] [CSES-1651 — Range Update Queries](https://cses.fi/problemset/task/1651)
- [ ] [CSES-1735 — Range Updates and Sums](https://cses.fi/problemset/task/1735)
- [ ] [VNOI-qmax — Giá trị lớn nhất](https://oj.vnoi.info/problem/qmax)
- [ ] [VNOI-qmax2 — Giá trị lớn nhất ver2](https://oj.vnoi.info/problem/qmax2)
- [ ] [DMOJ-dmopc15c1p6 — DMOPC '15 Contest 1 P6 - Lelei and Contest](https://dmoj.ca/problem/dmopc15c1p6) · đối chiếu bản lập chỉ mục trang chính thức

### Module 2.4: Fenwick Tree

- [ ] **Mục tiêu:** Point update/prefix query, nén tọa độ, offline sweep và BIT 2D.
- **Tiên quyết:** 1.2, thao tác bit
- **Trọng tâm và bẫy:** Fenwick dùng `i += i&-i` khi cập nhật và `i -= i&-i` khi lấy prefix; tránh index 0 trong vòng cập nhật. KQUERY đếm phần tử >k bằng sắp xếp truy vấn giảm theo k và kích hoạt vị trí bằng BIT.
- **Lịch:** tuần 18.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1648 — Dynamic Range Sum Queries](https://cses.fi/problemset/task/1648)
- [ ] [CSES-1144 — Salary Queries](https://cses.fi/problemset/task/1144)
- [ ] [VNOI-kquery — K-query](https://oj.vnoi.info/problem/kquery)
- [ ] [CSES-1739 — Forest Queries II](https://cses.fi/problemset/task/1739)

### Module 2.5: Euler Tour & Rerooting

- [ ] **Mục tiêu:** Cây con thành đoạn; chứng minh phép chuyển khi đổi gốc.
- **Tiên quyết:** 1.9, 1.11, 2.3 hoặc 2.4
- **Trọng tâm và bẫy:** Euler entry order ánh xạ cây con thành đoạn liên tiếp. Với tổng khoảng cách, chuyển gốc u→v dùng ans[v]=ans[u]+N-2*size[v]. Phân biệt Euler entry order và Euler walk dài 2N-1 dùng cho LCA/RMQ.
- **Lịch:** tuần 20.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1137 — Subtree Queries](https://cses.fi/problemset/task/1137)
- [ ] [CSES-1132 — Tree Distances I](https://cses.fi/problemset/task/1132)
- [ ] [CSES-1133 — Tree Distances II](https://cses.fi/problemset/task/1133)
- [ ] [CF-1187E — Tree Painting](https://codeforces.com/problemset/problem/1187/E) · CF 2100

### Module 2.6: DSU on Tree

- [ ] **Mục tiêu:** Gộp nhỏ vào lớn; phân biệt sao chép set O(N log²N) với sack O(N log N).
- **Tiên quyết:** 2.5, map/set
- **Trọng tâm và bẫy:** Small-to-large bằng set/map cân bằng thường O(N log²N); sack với mảng đếm phù hợp đạt O(N log N). Giữ con nặng, thêm các con nhẹ, xử lý đáp án rồi xóa nếu không keep. CSES Distinct Colors cũng có lời giải offline BIT.
- **Lịch:** tuần 21.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1139 — Distinct Colors](https://cses.fi/problemset/task/1139)
- [ ] [CF-600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) · CF 2300
- [ ] [CF-570D — Tree Requests](https://codeforces.com/problemset/problem/570/D) · CF 2200

### Module 2.7: Combinatorics & Modulo

- [ ] **Mục tiêu:** Nghịch đảo chỉ tồn tại khi gcd(a,m)=1; factorial modulo cần n<m.
- **Tiên quyết:** 1.5, 1.8
- **Trọng tâm và bẫy:** Fermat: a^(p-2) là nghịch đảo khi p nguyên tố và a không chia hết p. Factorial/inverse factorial trực tiếp cần n<p; nếu n≥p phải dùng phương pháp khác. Bao hàm loại trừ cần xác định rõ tập bị loại.
- **Lịch:** tuần 22.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1079 — Binomial Coefficients](https://cses.fi/problemset/task/1079)
- [ ] [CSES-1715 — Creating Strings II](https://cses.fi/problemset/task/1715)
- [ ] [CSES-1716 — Distributing Apples](https://cses.fi/problemset/task/1716)
- [ ] [CSES-1717 — Christmas Party](https://cses.fi/problemset/task/1717)
- [ ] [CF-300C — Beautiful Numbers](https://codeforces.com/problemset/problem/300/C) · CF 1800

### Module 2.8: Digit, Range, Bitmask & SOS DP

- [ ] **Mục tiêu:** Giới hạn trạng thái, leading zero, tight; phân biệt bitmask với SOS DP.
- **Tiên quyết:** 1.8, bitmask, 2.7
- **Trọng tâm và bẫy:** Digit DP thường có pos/tight/started và trạng thái điều kiện; đếm [L,R] bằng F(R)-F(L-1). Removal Game là DP đoạn/minimax, Elevator Rides là bitmask; SOS DP tổng trên tập con là một kỹ thuật khác.
- **Lịch:** tuần 23.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-2220 — Counting Numbers](https://cses.fi/problemset/task/2220)
- [ ] [CF-1036C — Classy Numbers](https://codeforces.com/problemset/problem/1036/C) · CF 1900
- [ ] [CSES-1097 — Removal Game](https://cses.fi/problemset/task/1097)
- [ ] [CSES-1653 — Elevator Rides](https://cses.fi/problemset/task/1653)
- [ ] [CSES-1690 — Hamiltonian Flights](https://cses.fi/problemset/task/1690)
- [ ] [CF-165E — Compatible Numbers](https://codeforces.com/problemset/problem/165/E) · CF 2200

### Module 2.9: Basic Geometry & Sweep Line

- [ ] **Mục tiêu:** Cross product bằng kiểu số đủ rộng, biên giao nhau, sự kiện cùng tọa độ.
- **Tiên quyết:** 1.1, tọa độ nguyên
- **Trọng tâm và bẫy:** Cross((b-a),(c-a)) xác định hướng; xét riêng thẳng hàng và bounding box. Shoelace cho hai lần diện tích. Quét giao điểm xử lý sự kiện cùng tọa độ nhất quán. Dùng __int128 nếu tích tọa độ vượt long long.
- **Lịch:** tuần 30.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-2189 — Point Location Test](https://cses.fi/problemset/task/2189)
- [ ] [CSES-2190 — Line Segment Intersection](https://cses.fi/problemset/task/2190)
- [ ] [CSES-2191 — Polygon Area](https://cses.fi/problemset/task/2191)
- [ ] [CSES-2193 — Polygon Lattice Points](https://cses.fi/problemset/task/2193)
- [ ] [CSES-1740 — Intersection Points](https://cses.fi/problemset/task/1740)

### Module 2.10: Meet in the Middle

- [ ] **Mục tiêu:** Sinh hai nửa, giữ số lần xuất hiện khi đếm và chọn cách kết hợp.
- **Tiên quyết:** 1.4, sinh tập con
- **Trọng tâm và bẫy:** Chia N≈40 thành hai nửa, sinh tổng rồi binary search/two pointers. Khi đếm số cách phải giữ tần suất của các tổng trùng. Bộ nhớ O(2^(N/2)); thời gian thường O(N·2^(N/2)).
- **Lịch:** tuần 10.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1628 — Meet in the Middle](https://cses.fi/problemset/task/1628)
- [ ] [CSES-1623 — Apple Division](https://cses.fi/problemset/task/1623)
- [ ] [CF-888E — Maximum Subsequence](https://codeforces.com/problemset/problem/888/E) · CF 1800
- [ ] [CF-1006F — Xor-Paths](https://codeforces.com/problemset/problem/1006/F) · CF 2100

## Tier 3 — Nâng cao

### Module 3.1: Mo & Sqrt Decomposition

- [ ] **Mục tiêu:** Truy vấn offline, add/remove đảo được; đối chiếu với lời giải BIT offline.
- **Tiên quyết:** 2.4, truy vấn offline
- **Trọng tâm và bẫy:** Mo sắp xếp theo block của L và R đổi chiều luân phiên; add/remove duy trì đáp án. B≈√N phù hợp N,Q cùng cỡ; điều chỉnh khi lệch nhiều. Mo on tree cần Euler walk hai lần và xử lý LCA riêng.
- **Lịch:** tuần 25.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1734 — Distinct Values Queries](https://cses.fi/problemset/task/1734)
- [ ] [CF-220B — Little Elephant and Array](https://codeforces.com/problemset/problem/220/B) · CF 1800
- [ ] [CF-86D — Powerful array](https://codeforces.com/problemset/problem/86/D) · CF 2200
- [ ] [SPOJ-COT2 — Count on a tree II](https://www.spoj.com/problems/COT2/) · đối chiếu bản lập chỉ mục trang chính thức

### Module 3.2: HLD & Centroid Decomposition

- [ ] **Mục tiêu:** HLD tách đường đi; centroid chia theo kích thước, tránh đếm trùng cặp.
- **Tiên quyết:** 1.11, 2.3, 2.5
- **Trọng tâm và bẫy:** HLD chọn con có subtree lớn nhất làm cạnh nặng; đường đi cắt O(log N) chuỗi, truy vấn với segment tree thường O(log²N). Centroid chia cây thành phần ≤N/2; đếm các cặp giữa những nhánh khác nhau trước khi gộp.
- **Lịch:** tuần 26, 27.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-2134 — Path Queries II](https://cses.fi/problemset/task/2134)
- [ ] [CF-343D — Water Tree](https://codeforces.com/problemset/problem/343/D) · CF 2100
- [ ] [CSES-2079 — Finding a Centroid](https://cses.fi/problemset/task/2079)
- [ ] [CF-321C — Ciel the Commander](https://codeforces.com/problemset/problem/321/C) · CF 2100
- [ ] [CSES-2080 — Fixed-Length Paths I](https://cses.fi/problemset/task/2080)
- [ ] [CSES-2081 — Fixed-Length Paths II](https://cses.fi/problemset/task/2081)

### Module 3.3: DP Optimization

- [ ] **Mục tiêu:** Chứng minh opt đơn điệu trước D&C; Knuth có điều kiện riêng; deque cần cửa sổ hợp lệ.
- **Tiên quyết:** 1.8, 2.8
- **Trọng tâm và bẫy:** D&C tối ưu dp[t][i]=min_j(dp[t-1][j]+cost(j,i)) khi opt[t][i] không giảm theo i. Knuth cho DP đoạn cần điều kiện mạnh hơn và quan hệ opt[l][r-1]≤opt[l][r]≤opt[l+1][r]. Chứng minh trước khi dùng template.
- **Lịch:** tuần 29.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-2086 — Subarray Squares](https://cses.fi/problemset/task/2086)
- [ ] [CF-321E — Ciel and Gondolas](https://codeforces.com/problemset/problem/321/E) · CF 2600
- [ ] [CF-868F — Yet Another Minimization Problem](https://codeforces.com/problemset/problem/868/F) · CF 2500
- [ ] [CSES-2087 — Houses and Schools](https://cses.fi/problemset/task/2087)
- [ ] [CSES-2088 — Knuth Division](https://cses.fi/problemset/task/2088)

### Module 3.4: Bipartite Matching

- [ ] **Mục tiêu:** Đường tăng, Hopcroft–Karp, König; matching có trọng số dùng Hungarian/flow.
- **Tiên quyết:** 1.9
- **Trọng tâm và bẫy:** Kuhn dùng đường tăng O(VE); Hopcroft–Karp O(E√V). Định lý König áp dụng đồ thị hai phía. School Dance là matching không trọng số; Task Assignment là nhánh matching có trọng số.
- **Lịch:** tuần 28.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1696 — School Dance](https://cses.fi/problemset/task/1696)
- [ ] [CF-1139E — Maximize Mex](https://codeforces.com/problemset/problem/1139/E) · CF 2400
- [ ] [CSES-2129 — Task Assignment](https://cses.fi/problemset/task/2129)

### Module 3.5: Block-Cut Tree

- [ ] **Mục tiêu:** Thành phần song liên thông đỉnh và quan hệ với đỉnh khớp; cần low-link và HLD.
- **Tiên quyết:** 2.2, 3.2
- **Trọng tâm và bẫy:** Block-cut tree có nút khối song liên thông và nút đỉnh khớp, khác bridge tree. Mỗi cạnh thuộc một khối; một đỉnh khớp có thể thuộc nhiều khối. Chuyên đề tự chọn sau lịch 36 tuần.
- **Lịch:** tự chọn sau khi đủ kiến thức tiên quyết.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CF-487E — Tourists](https://codeforces.com/problemset/problem/487/E) · CF 3200
- [ ] [CF-962F — Simple Cycles Edges](https://codeforces.com/problemset/problem/962/F) · CF 2400

### Module 3.6: Matrix, Möbius & Expectation

- [ ] **Mục tiêu:** Lũy thừa ma trận, đảo Möbius; kỳ vọng tuyến tính không cần độc lập.
- **Tiên quyết:** 1.5, 1.8, 2.7
- **Trọng tâm và bẫy:** Lũy thừa ma trận S×S chạy O(S³ log K). Đếm cặp coprime bằng tổng μ(d)·C(cnt[d],2). Kỳ vọng tuyến tính áp dụng không cần độc lập; đó là nhánh luyện thêm, không bắt buộc học cả ba trong một tuần.
- **Lịch:** tuần 32.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1722 — Fibonacci Numbers](https://cses.fi/problemset/task/1722)
- [ ] [CSES-1723 — Graph Paths I](https://cses.fi/problemset/task/1723)
- [ ] [CSES-2417 — Counting Coprime Pairs](https://cses.fi/problemset/task/2417)
- [ ] [CSES-1725 — Dice Probability](https://cses.fi/problemset/task/1725)
- [ ] [CSES-1726 — Moving Robots](https://cses.fi/problemset/task/1726)
- [ ] [CF-1265E — Beautiful Mirrors](https://codeforces.com/problemset/problem/1265/E) · CF 2100

### Module 3.7: Convex Hull

- [ ] **Mục tiêu:** Monotone chain, điểm thẳng hàng, tích có hướng; bài khoảng cách gần nhất là nhánh mở rộng.
- **Tiên quyết:** 2.9, sắp xếp
- **Trọng tâm và bẫy:** Monotone chain dựng convex hull O(N log N); quyết định giữ/xóa điểm thẳng hàng theo đề. Rotating calipers và Minkowski sum học sau. Minimum Euclidean Distance là bài chia để trị/đường quét, không phải bài áp dụng hull trực tiếp.
- **Lịch:** tuần 30.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-2195 — Convex Hull](https://cses.fi/problemset/task/2195)
- [ ] [CSES-2194 — Minimum Euclidean Distance](https://cses.fi/problemset/task/2194)
- [ ] [CF-166B — Polygons](https://codeforces.com/problemset/problem/166/B) · CF 2100

### Module 3.8: Game Theory

- [ ] **Mục tiêu:** Nim-sum, trạng thái thắng/thua, mex; kiểm tra luật misère riêng.
- **Tiên quyết:** 1.8, bitwise XOR
- **Trọng tâm và bẫy:** Nim thường thua khi XOR=0; Nim misère xử lý riêng khi mọi đống có kích thước 1. Grundy dùng mex của trạng thái kế tiếp cho trò chơi vô tư hữu hạn không chu trình; tổng các game độc lập ghép bằng XOR.
- **Lịch:** tuần 31.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1098 — Nim Game II](https://cses.fi/problemset/task/1098)
- [ ] [CSES-1099 — Stair Game](https://cses.fi/problemset/task/1099)
- [ ] [CSES-1097 — Removal Game](https://cses.fi/problemset/task/1097)
- [ ] [CSES-2207 — Grundy's Game](https://cses.fi/problemset/task/2207)
- [ ] [CF-15C — Industrial Nim](https://codeforces.com/problemset/problem/15/C) · CF 2000

### Module 3.9: Parallel Binary Search & Ternary Search

- [ ] **Mục tiêu:** PBS cần mốc thời gian đơn điệu; tam phân cần hàm đơn đỉnh.
- **Tiên quyết:** 1.4, 2.4
- **Trọng tâm và bẫy:** Parallel binary search gom các câu hỏi theo mid rồi phát lại sự kiện bằng BIT/DSU; độ phức tạp gồm chi phí cấu trúc dữ liệu ở mỗi vòng. Tam phân cần hàm đơn đỉnh; miền nguyên phải kiểm tra các điểm cuối. Hai kỹ thuật này học độc lập.
- **Lịch:** tự chọn sau khi đủ kiến thức tiên quyết.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [OJUZ-POI11-met — Meteors](https://oj.uz/problem/view/POI11_met)
- [ ] [CF-780B — The Meeting Place Cannot Be Changed](https://codeforces.com/problemset/problem/780/B) · CF 1600
- [ ] [CF-439D — Devu and his Brother](https://codeforces.com/problemset/problem/439/D) · CF 1700

## Tier 4 — Chuyên sâu và tự chọn

### Module 4.1: CHT & Aliens Trick

- [ ] **Mục tiêu:** Phân biệt CHT có thứ tự và Li Chao; WQS cần chứng minh và quy tắc hòa.
- **Tiên quyết:** 3.3, 2.9
- **Trọng tâm và bẫy:** CHT chuyển DP tuyến tính thành truy vấn đường thẳng. CHT deque cần điều kiện thứ tự slope và x; Li Chao dùng khi x không theo thứ tự. Aliens trick thêm phạt λ rồi tìm λ, cần chứng minh tính lồi/đơn điệu và cách phá hòa theo số nhóm.
- **Lịch:** tuần 33.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-2084 — Monster Game I](https://cses.fi/problemset/task/2084)
- [ ] [CSES-2085 — Monster Game II](https://cses.fi/problemset/task/2085)
- [ ] [CF-319C — Kalila and Dimna in the Logging Industry](https://codeforces.com/problemset/problem/319/C) · CF 2100
- [ ] [CF-1083E — The Fair Nut and Rectangles](https://codeforces.com/problemset/problem/1083/E) · CF 2400
- [ ] [OJUZ-IOI16-aliens — Aliens](https://oj.uz/problem/view/IOI16_aliens)

### Module 4.2: Flow, Min-Cut & MCMF

- [ ] **Mục tiêu:** Mạng dư, cạnh ngược, mô hình min-cut; MCMF cần xử lý chi phí và thế đỉnh.
- **Tiên quyết:** 1.9, 2.1
- **Trọng tâm và bẫy:** Dinic dùng level graph và blocking flow; cài cạnh ngược theo index, long long cho capacity. MCMF với Dijkstra cần reduced cost hợp lệ và thế đỉnh khởi tạo đúng khi có chi phí âm. Min-cut closure quy đổi lợi ích/chi phí thành capacity.
- **Lịch:** tuần 34.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1694 — Download Speed](https://cses.fi/problemset/task/1694)
- [ ] [CSES-1695 — Police Chase](https://cses.fi/problemset/task/1695)
- [ ] [CSES-1711 — Distinct Routes](https://cses.fi/problemset/task/1711)
- [ ] [CF-1082G — Petya and Graph](https://codeforces.com/problemset/problem/1082/G) · CF 2400
- [ ] [CSES-2130 — Distinct Routes II](https://cses.fi/problemset/task/2130)
- [ ] [CSES-2129 — Task Assignment](https://cses.fi/problemset/task/2129)

### Module 4.3: 2-SAT

- [ ] **Mục tiêu:** Mỗi mệnh đề hai literal sinh hai cung; kiểm tra biến và phủ định cùng SCC.
- **Tiên quyết:** 2.2
- **Trọng tâm và bẫy:** Mệnh đề (a∨b) tạo ¬a→b và ¬b→a. Vô nghiệm khi x và ¬x cùng SCC; thứ tự SCC dùng dựng nghiệm phụ thuộc cách đánh số của thuật toán. Luôn kiểm tra lại mọi mệnh đề với nghiệm thu được.
- **Lịch:** tuần 28.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1684 — Giant Pizza](https://cses.fi/problemset/task/1684)
- [ ] [CF-1215F — Radio Stations](https://codeforces.com/problemset/problem/1215/F) · CF 2700

### Module 4.4: Miller–Rabin, Pollard–Rho & CRT

- [ ] **Mục tiêu:** Tránh tràn nhân modulo; base Miller–Rabin phải đúng miền 64-bit; CRT cần điều kiện tương thích.
- **Tiên quyết:** 1.5, 2.7, số học 64-bit
- **Trọng tâm và bẫy:** Miller–Rabin cần bộ base đủ cho miền số; Pollard–Rho là thuật toán ngẫu nhiên với thời gian kỳ vọng, cần retry. CRT với modulo không nguyên tố cùng nhau cần phần dư tương thích modulo gcd. Next Prime luyện kiểm tra nguyên tố; CRT là nhánh lý thuyết bổ sung.
- **Lịch:** tự chọn sau khi đủ kiến thức tiên quyết.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CF-1033D — Divisors](https://codeforces.com/problemset/problem/1033/D) · CF 2000
- [ ] [CSES-3396 — Next Prime](https://cses.fi/problemset/task/3396)

### Module 4.5: Persistent Tree, Li Chao & Treap

- [ ] **Mục tiêu:** Path copying, split/merge, lazy reversal; persistent đếm >k khác truy vấn kth.
- **Tiên quyết:** 2.3, 2.4, 4.1
- **Trọng tâm và bẫy:** Persistent segment tree tạo O(log N) nút cho mỗi point update. Treap có split/merge và lazy reversal; độ phức tạp kỳ vọng O(log N). KQUERY hỏi số phần tử >k; bài kth đòi hỏi truy vấn khác trên hai phiên bản đếm.
- **Lịch:** tuần 33, 35.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1737 — Range Queries and Copies](https://cses.fi/problemset/task/1737)
- [ ] [VNOI-kquery — K-query](https://oj.vnoi.info/problem/kquery)
- [ ] [CSES-2073 — Substring Reversals](https://cses.fi/problemset/task/2073)
- [ ] [CSES-2072 — Cut and Paste](https://cses.fi/problemset/task/2072)
- [ ] [CSES-2085 — Monster Game II](https://cses.fi/problemset/task/2085)

### Module 4.6: Dynamic Trees

- [ ] **Mục tiêu:** Link/cut/evert và lazy reverse trong splay; luyện sau HLD, DSU và treap.
- **Tiên quyết:** 3.2, 4.5, splay tree
- **Trọng tâm và bẫy:** Link-cut tree duy trì các preferred path bằng splay; push lazy reverse trước rotate. `access`/`makeroot` không phải Euler tour cố định. Stern–Brocot là chủ đề phân số độc lập, không phải kiến thức tiên quyết của LCT.
- **Lịch:** tự chọn sau khi đủ kiến thức tiên quyết.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CF-1137F — Matches Are Not a Child's Play ](https://codeforces.com/problemset/problem/1137/F) · CF 3400
- [ ] [CF-117E — Tree or not Tree](https://codeforces.com/problemset/problem/117/E) · CF 2900

### Module 4.7: Advanced String

- [ ] **Mục tiêu:** Trie DP, Aho–Corasick, suffix array/LCP và suffix automaton; chọn theo yêu cầu.
- **Tiên quyết:** 1.10, 1.8
- **Trọng tâm và bẫy:** Word Combinations dùng trie + DP làm bước đệm; Aho–Corasick xử lý nhiều mẫu với failure links. Suffix array+LCP và SAM đều có thể đếm substring, với cấu trúc trạng thái khác nhau. SAM dùng len/link và clone, cần kiểm tra reset trạng thái khi mở rộng.
- **Lịch:** tuần 35.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CSES-1731 — Word Combinations](https://cses.fi/problemset/task/1731)
- [ ] [CSES-2102 — Finding Patterns](https://cses.fi/problemset/task/2102)
- [ ] [CSES-2103 — Counting Patterns](https://cses.fi/problemset/task/2103)
- [ ] [CSES-2104 — Pattern Positions](https://cses.fi/problemset/task/2104)
- [ ] [CSES-2105 — Distinct Substrings](https://cses.fi/problemset/task/2105)
- [ ] [CSES-2108 — Substring Order I](https://cses.fi/problemset/task/2108)
- [ ] [CSES-2109 — Substring Order II](https://cses.fi/problemset/task/2109)
- [ ] [MARISA-639 — Gene bank](https://marisaoj.com/problem/639) · MarisaOJ rating 2200 (thang riêng) · đối chiếu bản lập chỉ mục trang chính thức

### Module 4.8: Interactive & Constructive

- [ ] **Mục tiêu:** Giao thức hỏi/đáp, flush, giới hạn truy vấn; chứng minh cấu hình trước khi code.
- **Tiên quyết:** 1.4, 1.9, chứng minh quy nạp
- **Trọng tâm và bẫy:** Interactive phải flush sau câu hỏi, tuân thủ giới hạn và dừng khi judge báo lỗi. Constructive cần chứng minh cấu hình thỏa mọi ràng buộc. Đây là dạng bài xuyên nhiều mức độ, không mặc định là CF 2400+.
- **Lịch:** tự chọn sau khi đủ kiến thức tiên quyết.

Bài tập theo hướng tiếp cận từ nhập môn đến mở rộng; thứ tự này là gợi ý sư phạm, không phải sắp xếp rating tuyệt đối:

- [ ] [CF-1520F1 — Guess the K-th Zero (Easy version)](https://codeforces.com/problemset/problem/1520/F1) · CF 1600
- [ ] [CF-1470D — Strange Housing](https://codeforces.com/problemset/problem/1470/D) · CF 2200
- [ ] [CF-1355D — Game With Array](https://codeforces.com/problemset/problem/1355/D) · CF 1400

## Lịch giảng dạy và luyện tập 36 tuần

Tuần 12, 24 và 36 là **bài kiểm tra ôn tập**, dùng lại bài đã học. Nếu còn nhớ lời giải, thay bằng bài mở rộng cùng module có độ khó phù hợp. Kết quả kiểm tra không đo tương đương một kỳ thi hay bảo đảm rating.

| Tuần | Chuyên đề | Bắt buộc / ôn tập | Mở rộng | Tiêu chí đầu ra |
| :---: | :--- | :--- | :--- | :--- |
| 01 | C++ & STL | [CF-4A — Watermelon](https://codeforces.com/problemset/problem/4/A)<br>[CF-231A — Team](https://codeforces.com/problemset/problem/231/A)<br>[CSES-1068 — Weird Algorithm](https://cses.fi/problemset/task/1068)<br>[CSES-1083 — Missing Number](https://cses.fi/problemset/task/1083) | [CF-158A — Next Round](https://codeforces.com/problemset/problem/158/A)<br>[CSES-1069 — Repetitions](https://cses.fi/problemset/task/1069) | Tự viết I/O, chọn long long và phân tích độ phức tạp 4 lời giải. |
| 02 | Prefix Sum & Difference Array | [CSES-1646 — Static Range Sum Queries](https://cses.fi/problemset/task/1646)<br>[DMOJ-dmopc14c2p4 — DMOPC '14 Contest 2 P4 - Deforestation](https://dmoj.ca/problem/dmopc14c2p4)<br>[CSES-1652 — Forest Queries](https://cses.fi/problemset/task/1652)<br>[CF-433B — Kuriyama Mirai's Stones](https://codeforces.com/problemset/problem/433/B) | [CF-1398C — Good Subarrays](https://codeforces.com/problemset/problem/1398/C)<br>[CSES-1662 — Subarray Divisibility](https://cses.fi/problemset/task/1662) | Giải thích truy vấn O(1), làm đúng biên 1D/2D và tự kiểm tra mảng hiệu. |
| 03 | Two Pointers | [CF-381A — Sereja and Dima](https://codeforces.com/problemset/problem/381/A)<br>[CSES-1640 — Sum of Two Values](https://cses.fi/problemset/task/1640)<br>[CF-279B — Books](https://codeforces.com/problemset/problem/279/B)<br>[CSES-1660 — Subarray Sums I](https://cses.fi/problemset/task/1660) | [CSES-1141 — Playlist](https://cses.fi/problemset/task/1141)<br>[CF-676C — Vasya and String](https://codeforces.com/problemset/problem/676/C) | Chứng minh tổng số bước O(N); nêu phản ví dụ nếu mảng có số âm. |
| 04 | Binary Search | [CF-706B — Interesting drink](https://codeforces.com/problemset/problem/706/B)<br>[CSES-1620 — Factory Machines](https://cses.fi/problemset/task/1620)<br>[CSES-1085 — Array Division](https://cses.fi/problemset/task/1085)<br>[CF-1201C — Maximum Median](https://codeforces.com/problemset/problem/1201/C) | [CF-1118D2 — Coffee and Coursework (Hard Version)](https://codeforces.com/problemset/problem/1118/D2) | Tự viết check đơn điệu, cận tìm kiếm và kiểm tra tràn số. |
| 05 | Monotonic Stack & Deque | [CSES-1645 — Nearest Smaller Values](https://cses.fi/problemset/task/1645)<br>[VNOI-c11pairs — Đếm cặp](https://oj.vnoi.info/problem/c11pairs)<br>[CSES-1644 — Maximum Subarray Sum II](https://cses.fi/problemset/task/1644) | [CF-817D — Imbalanced Array](https://codeforces.com/problemset/problem/817/D) | Giải thích bất biến stack/deque và phân tích amortized O(N). |
| 06 | Number Theory | [CSES-1095 — Exponentiation](https://cses.fi/problemset/task/1095)<br>[CSES-1713 — Counting Divisors](https://cses.fi/problemset/task/1713)<br>[CF-230B — T-primes](https://codeforces.com/problemset/problem/230/B)<br>[CSES-1081 — Common Divisors](https://cses.fi/problemset/task/1081) | [CSES-1712 — Exponentiation II](https://cses.fi/problemset/task/1712) | Tự cài gcd, sàng và powmod; kiểm tra 1, số chính phương, số lớn. |
| 07 | DFS & BFS | [CSES-1192 — Counting Rooms](https://cses.fi/problemset/task/1192)<br>[CSES-1667 — Message Route](https://cses.fi/problemset/task/1667)<br>[CSES-1193 — Labyrinth](https://cses.fi/problemset/task/1193)<br>[CSES-1668 — Building Teams](https://cses.fi/problemset/task/1668) | [CF-500A — New Year Transportation](https://codeforces.com/problemset/problem/500/A) | Duyệt đồ thị không liên thông, truy vết BFS và xử lý stack sâu. |
| 08 | DSU & DAG | [VNOI-ioibin — Các thùng nước](https://oj.vnoi.info/problem/ioibin)<br>[CSES-1676 — Road Construction](https://cses.fi/problemset/task/1676)<br>[CF-25D — Roads not only in Berland](https://codeforces.com/problemset/problem/25/D)<br>[CSES-1679 — Course Schedule](https://cses.fi/problemset/task/1679) | [CSES-1680 — Longest Flight Route](https://cses.fi/problemset/task/1680)<br>[CSES-1681 — Game Routes](https://cses.fi/problemset/task/1681) | Tự cài union by size; nhận diện chu trình trước khi dùng topo. |
| 09 | DP cơ bản | [CSES-1633 — Dice Combinations](https://cses.fi/problemset/task/1633)<br>[CSES-1634 — Minimizing Coins](https://cses.fi/problemset/task/1634)<br>[CSES-1158 — Book Shop](https://cses.fi/problemset/task/1158)<br>[CSES-1638 — Grid Paths I](https://cses.fi/problemset/task/1638) | [CSES-1639 — Edit Distance](https://cses.fi/problemset/task/1639) | Viết trạng thái/chuyển trạng thái, kiểm tra thứ tự duyệt balo 0/1. |
| 10 | LIS, LCS & Meet in the Middle | [CSES-1145 — Increasing Subsequence](https://cses.fi/problemset/task/1145)<br>[VNOI-qbstr — Xâu con chung dài nhất](https://oj.vnoi.info/problem/qbstr)<br>[CSES-1623 — Apple Division](https://cses.fi/problemset/task/1623)<br>[CSES-1628 — Meet in the Middle](https://cses.fi/problemset/task/1628) | [CF-888E — Maximum Subsequence](https://codeforces.com/problemset/problem/888/E)<br>[CF-1006F — Xor-Paths](https://codeforces.com/problemset/problem/1006/F) | Phân biệt subsequence/substring; ghép hai nửa và đếm phần tử trùng. |
| 11 | Chuỗi, KMP & Trie | [CSES-1753 — String Matching](https://cses.fi/problemset/task/1753)<br>[CSES-1732 — Finding Borders](https://cses.fi/problemset/task/1732)<br>[CSES-1733 — Finding Periods](https://cses.fi/problemset/task/1733)<br>[MARISA-237 — Prefix](https://marisaoj.com/problem/237) | [CF-1200E — Compress Words](https://codeforces.com/problemset/problem/1200/E) | Tự viết prefix function và giải thích quy tắc fallback. |
| 12 | Đánh giá nền tảng | [CSES-1083 — Missing Number](https://cses.fi/problemset/task/1083)<br>[CF-279B — Books](https://codeforces.com/problemset/problem/279/B)<br>[CSES-1633 — Dice Combinations](https://cses.fi/problemset/task/1633)<br>[CSES-1667 — Message Route](https://cses.fi/problemset/task/1667)<br>[CSES-1753 — String Matching](https://cses.fi/problemset/task/1753) | — | 120 phút; mục tiêu 4/5 bài, giải thích ít nhất 2 bất biến. |
| 13 | Shortest Path | [CSES-1671 — Shortest Routes I](https://cses.fi/problemset/task/1671)<br>[CSES-1672 — Shortest Routes II](https://cses.fi/problemset/task/1672)<br>[CF-20C — Dijkstra?](https://codeforces.com/problemset/problem/20/C)<br>[CSES-1195 — Flight Discount](https://cses.fi/problemset/task/1195) | — | Chọn BFS/Dijkstra/Floyd đúng điều kiện và truy vết đường đi. |
| 14 | MST & ôn DSU | [CSES-1675 — Road Reparation](https://cses.fi/problemset/task/1675)<br>[CSES-1666 — Building Roads](https://cses.fi/problemset/task/1666) | [CF-25D — Roads not only in Berland](https://codeforces.com/problemset/problem/25/D) | Cài Kruskal, phát hiện đồ thị không liên thông; stress test cây khung nhỏ. |
| 15 | SCC, Cầu & Khớp | [CSES-1682 — Flight Routes Check](https://cses.fi/problemset/task/1682)<br>[CSES-1683 — Planets and Kingdoms](https://cses.fi/problemset/task/1683)<br>[CF-427C — Checkposts](https://codeforces.com/problemset/problem/427/C)<br>[CF-118E — Bertown roads](https://codeforces.com/problemset/problem/118/E) | [CSES-2076 — Necessary Roads](https://cses.fi/problemset/task/2076)<br>[CSES-2077 — Necessary Cities](https://cses.fi/problemset/task/2077) | Tự cài low-link, nén SCC; kiểm tra đa cạnh và thành phần rời. |
| 16 | Segment Tree | [CSES-1649 — Dynamic Range Minimum Queries](https://cses.fi/problemset/task/1649)<br>[CF-339D — Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D)<br>[CSES-1143 — Hotel Queries](https://cses.fi/problemset/task/1143) | [VNOI-qmax — Giá trị lớn nhất](https://oj.vnoi.info/problem/qmax) | Xác định phép gộp/identity; đi trên cây tìm vị trí đầu thỏa mãn. |
| 17 | Lazy Propagation | [CSES-1651 — Range Update Queries](https://cses.fi/problemset/task/1651)<br>[CSES-1735 — Range Updates and Sums](https://cses.fi/problemset/task/1735)<br>[VNOI-qmax2 — Giá trị lớn nhất ver2](https://oj.vnoi.info/problem/qmax2) | [DMOJ-dmopc15c1p6 — DMOPC '15 Contest 1 P6 - Lelei and Contest](https://dmoj.ca/problem/dmopc15c1p6) | Hợp thành add/set đúng thứ tự; đối chiếu với mảng brute force. |
| 18 | Fenwick & Offline Sweep | [CSES-1648 — Dynamic Range Sum Queries](https://cses.fi/problemset/task/1648)<br>[CSES-1144 — Salary Queries](https://cses.fi/problemset/task/1144)<br>[VNOI-kquery — K-query](https://oj.vnoi.info/problem/kquery)<br>[CSES-1739 — Forest Queries II](https://cses.fi/problemset/task/1739) | — | Đếm phần tử >k bằng offline BIT; giải thích nén tọa độ. |
| 19 | Binary Lifting & LCA | [CSES-1687 — Company Queries I](https://cses.fi/problemset/task/1687)<br>[CSES-1688 — Company Queries II](https://cses.fi/problemset/task/1688)<br>[CSES-1135 — Distance Queries](https://cses.fi/problemset/task/1135) | [CSES-1136 — Counting Paths](https://cses.fi/problemset/task/1136) | Truy vấn tổ tiên, LCA và khoảng cách O(log N). |
| 20 | Euler Tour & Rerooting | [CSES-1137 — Subtree Queries](https://cses.fi/problemset/task/1137)<br>[CSES-1132 — Tree Distances I](https://cses.fi/problemset/task/1132)<br>[CSES-1133 — Tree Distances II](https://cses.fi/problemset/task/1133) | [CF-1187E — Tree Painting](https://codeforces.com/problemset/problem/1187/E) | Chuyển truy vấn cây con thành đoạn và suy ra công thức đổi gốc. |
| 21 | DSU on Tree | [CSES-1139 — Distinct Colors](https://cses.fi/problemset/task/1139)<br>[CF-600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | [CF-570D — Tree Requests](https://codeforces.com/problemset/problem/570/D) | Phân biệt độ phức tạp small-to-large set và sack dùng mảng đếm. |
| 22 | Modulo & Tổ hợp | [CSES-1079 — Binomial Coefficients](https://cses.fi/problemset/task/1079)<br>[CSES-1715 — Creating Strings II](https://cses.fi/problemset/task/1715)<br>[CSES-1716 — Distributing Apples](https://cses.fi/problemset/task/1716)<br>[CSES-1717 — Christmas Party](https://cses.fi/problemset/task/1717) | [CF-300C — Beautiful Numbers](https://codeforces.com/problemset/problem/300/C) | Giải thích điều kiện nghịch đảo; tiền xử lý factorial/invfactorial. |
| 23 | Digit, Range & Bitmask DP | [CSES-2220 — Counting Numbers](https://cses.fi/problemset/task/2220)<br>[CF-1036C — Classy Numbers](https://codeforces.com/problemset/problem/1036/C)<br>[CSES-1097 — Removal Game](https://cses.fi/problemset/task/1097)<br>[CSES-1653 — Elevator Rides](https://cses.fi/problemset/task/1653) | [CSES-1690 — Hamiltonian Flights](https://cses.fi/problemset/task/1690)<br>[CF-165E — Compatible Numbers](https://codeforces.com/problemset/problem/165/E) | Chọn trạng thái đủ thông tin; ước tính số trạng thái trước khi cài. |
| 24 | Đánh giá trung cấp | [CSES-1675 — Road Reparation](https://cses.fi/problemset/task/1675)<br>[CSES-1649 — Dynamic Range Minimum Queries](https://cses.fi/problemset/task/1649)<br>[CSES-1688 — Company Queries II](https://cses.fi/problemset/task/1688)<br>[CSES-1079 — Binomial Coefficients](https://cses.fi/problemset/task/1079)<br>[CSES-2220 — Counting Numbers](https://cses.fi/problemset/task/2220) | — | 180 phút; mục tiêu 3/5 bài độc lập, upsolve toàn bộ sau thi. |
| 25 | Mo & Sqrt Decomposition | [CSES-1734 — Distinct Values Queries](https://cses.fi/problemset/task/1734)<br>[CF-220B — Little Elephant and Array](https://codeforces.com/problemset/problem/220/B)<br>[CF-86D — Powerful array](https://codeforces.com/problemset/problem/86/D) | [SPOJ-COT2 — Count on a tree II](https://www.spoj.com/problems/COT2/) | Viết add/remove đảo được; so sánh Mo với BIT offline. |
| 26 | Heavy-Light Decomposition | [CSES-2134 — Path Queries II](https://cses.fi/problemset/task/2134)<br>[CF-343D — Water Tree](https://codeforces.com/problemset/problem/343/D) | — | Chia đường đi thành O(log N) đoạn; stress test so với duyệt đường đi. |
| 27 | Centroid Decomposition | [CSES-2079 — Finding a Centroid](https://cses.fi/problemset/task/2079)<br>[CF-321C — Ciel the Commander](https://codeforces.com/problemset/problem/321/C)<br>[CSES-2080 — Fixed-Length Paths I](https://cses.fi/problemset/task/2080) | [CSES-2081 — Fixed-Length Paths II](https://cses.fi/problemset/task/2081) | Phân rã cân bằng; đếm đường đi qua centroid không trùng. |
| 28 | Matching & 2-SAT | [CSES-1696 — School Dance](https://cses.fi/problemset/task/1696)<br>[CF-1139E — Maximize Mex](https://codeforces.com/problemset/problem/1139/E)<br>[CSES-1684 — Giant Pizza](https://cses.fi/problemset/task/1684) | [CF-1215F — Radio Stations](https://codeforces.com/problemset/problem/1215/F)<br>[CSES-2129 — Task Assignment](https://cses.fi/problemset/task/2129) | Mô hình hóa ghép cặp và mệnh đề; truy vết nghiệm hợp lệ. |
| 29 | DP Optimization | [CSES-2086 — Subarray Squares](https://cses.fi/problemset/task/2086)<br>[CF-321E — Ciel and Gondolas](https://codeforces.com/problemset/problem/321/E) | [CF-868F — Yet Another Minimization Problem](https://codeforces.com/problemset/problem/868/F)<br>[CSES-2087 — Houses and Schools](https://cses.fi/problemset/task/2087)<br>[CSES-2088 — Knuth Division](https://cses.fi/problemset/task/2088) | Chứng minh opt đơn điệu; so sánh lời giải tối ưu với O(KN²). |
| 30 | Geometry & Convex Hull | [CSES-2189 — Point Location Test](https://cses.fi/problemset/task/2189)<br>[CSES-2190 — Line Segment Intersection](https://cses.fi/problemset/task/2190)<br>[CSES-2191 — Polygon Area](https://cses.fi/problemset/task/2191)<br>[CSES-2195 — Convex Hull](https://cses.fi/problemset/task/2195) | [CSES-1740 — Intersection Points](https://cses.fi/problemset/task/1740)<br>[CSES-2193 — Polygon Lattice Points](https://cses.fi/problemset/task/2193)<br>[CF-166B — Polygons](https://codeforces.com/problemset/problem/166/B) | Xử lý thẳng hàng, điểm trùng, biên đa giác và tràn cross product. |
| 31 | Game Theory | [CSES-1098 — Nim Game II](https://cses.fi/problemset/task/1098)<br>[CSES-1099 — Stair Game](https://cses.fi/problemset/task/1099)<br>[CF-15C — Industrial Nim](https://codeforces.com/problemset/problem/15/C) | [CSES-2207 — Grundy's Game](https://cses.fi/problemset/task/2207) | Chứng minh thắng/thua; phân biệt Nim thường với misère. |
| 32 | Matrix, Möbius & Kỳ vọng | [CSES-1722 — Fibonacci Numbers](https://cses.fi/problemset/task/1722)<br>[CSES-1723 — Graph Paths I](https://cses.fi/problemset/task/1723)<br>[CSES-2417 — Counting Coprime Pairs](https://cses.fi/problemset/task/2417) | [CSES-1725 — Dice Probability](https://cses.fi/problemset/task/1725)<br>[CSES-1726 — Moving Robots](https://cses.fi/problemset/task/1726)<br>[CF-1265E — Beautiful Mirrors](https://codeforces.com/problemset/problem/1265/E) | Tự cài ma trận, suy ra công thức đếm coprime; kỳ vọng là nhánh mở rộng. |
| 33 | CHT & Li Chao | [CSES-2084 — Monster Game I](https://cses.fi/problemset/task/2084)<br>[CF-319C — Kalila and Dimna in the Logging Industry](https://codeforces.com/problemset/problem/319/C)<br>[CSES-2085 — Monster Game II](https://cses.fi/problemset/task/2085) | [CF-1083E — The Fair Nut and Rectangles](https://codeforces.com/problemset/problem/1083/E)<br>[OJUZ-IOI16-aliens — Aliens](https://oj.uz/problem/view/IOI16_aliens) | Xác định slope/x có đơn điệu; dùng Li Chao khi thiếu thứ tự. |
| 34 | Flow & Min-Cut | [CSES-1694 — Download Speed](https://cses.fi/problemset/task/1694)<br>[CSES-1695 — Police Chase](https://cses.fi/problemset/task/1695)<br>[CSES-1711 — Distinct Routes](https://cses.fi/problemset/task/1711) | [CF-1082G — Petya and Graph](https://codeforces.com/problemset/problem/1082/G)<br>[CSES-2130 — Distinct Routes II](https://cses.fi/problemset/task/2130) | Dựng mạng dư, truy vết flow và giải thích cut tương ứng bài gốc. |
| 35 | Persistent Tree & nhánh chuyên sâu | [CSES-1737 — Range Queries and Copies](https://cses.fi/problemset/task/1737)<br>[CSES-2073 — Substring Reversals](https://cses.fi/problemset/task/2073)<br>[CSES-1731 — Word Combinations](https://cses.fi/problemset/task/1731) | [CSES-2102 — Finding Patterns](https://cses.fi/problemset/task/2102)<br>[CSES-2105 — Distinct Substrings](https://cses.fi/problemset/task/2105) | Path copying đúng; split/merge đảo đoạn; trie DP trước Aho/SAM. |
| 36 | Tổng kết & chiến thuật đội | [CSES-2134 — Path Queries II](https://cses.fi/problemset/task/2134)<br>[CSES-1696 — School Dance](https://cses.fi/problemset/task/1696)<br>[CSES-2195 — Convex Hull](https://cses.fi/problemset/task/2195)<br>[CSES-1694 — Download Speed](https://cses.fi/problemset/task/1694)<br>[CSES-1737 — Range Queries and Copies](https://cses.fi/problemset/task/1737) | — | 300 phút; chia người đọc đề, chọn 3 bài vừa sức và upsolve phần còn lại. |

## Bài bổ sung ngoài module

- [ ] [DMOJ-cco15p2 — CCO '15 P2 - Artskjid](https://dmoj.ca/problem/cco15p2) · đối chiếu bản lập chỉ mục trang chính thức — Bitmask DP on Graph, Hamiltonian Path

## Ghi chú rà soát danh mục

Đã thay link MarisaOJ dạng slug chưa xác định bằng bài có mã số; gộp bài A2OJ về Codeforces để tránh đếm trùng; sửa KQUERY thành đếm số phần tử >k trong đoạn. Loại các mục chưa xác định được đề cụ thể như `timkiemnhiphan`, `voi14_pnumber`, `lca`, `voi21_rmat`, `voi20_bus`, `CEOI19_cloud`; không kết luận rằng các bài gốc không tồn tại. Word Combinations dùng mã CSES 1731. COT2 dùng trang gốc SPOJ thay cho mirror VNOJ trả HTTP 404.

## Import vào Notion

1. Import `CP_Roadmap_Notion.md` bằng Markdown để có tài liệu học. Checkbox, heading và bảng dùng Markdown tiêu chuẩn; cách hiển thị có thể cần chỉnh sau import.
2. Import `master_curated_problems.csv` bằng CSV để có database bài tập; đặt `Problem_Name` làm cột tiêu đề, `URL`/`Editorial_URL` thành URL, `Status` thành Select.
3. Các cột `Status`, `Attempt_Date`, `Minutes`, `Hints_Used`, `Takeaway`, `Next_Review` dùng ghi kết quả. Bộ sinh chỉ bảo toàn tiến độ trong workbook Excel cục bộ; CSV mới là bản danh mục ban đầu, không tự đồng bộ tiến độ Notion.
4. `Full_Master_Library` trong Excel là thư viện gốc được sao chép để tra cứu, chưa được xác minh như danh mục chọn lọc.

Sinh lại tài liệu bằng `python scripts/generate_curriculum_and_sheets.py`. Cập nhật nguồn trước khi sinh bằng `python scripts/refresh_curriculum_sources.py`. Không cần truy cập mạng để sinh lại từ snapshot đã lưu.
