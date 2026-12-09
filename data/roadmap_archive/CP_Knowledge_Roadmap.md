# Roadmap kiến thức Competitive Programming — từ nền tảng đến chuyên sâu

**Phạm vi:** thuật toán, cấu trúc dữ liệu, toán và phương pháp suy luận trong CP; dùng cho Codeforces, ICPC, OLP, VOI và hướng mở rộng IOI/TST. **Biên soạn:** 19/10/2026.

Roadmap này tổ chức kiến thức thành các nhánh có tiên quyết. Mỗi ô là một nội dung cần hiểu: định nghĩa, ý tưởng, chứng minh, giới hạn áp dụng hoặc cách kết hợp. Các mức dưới đây biểu thị độ sâu kiến thức, không quy đổi sang rating Codeforces.

| Mức | Ý nghĩa | Cách học |
| :--- | :--- | :--- |
| **N — Nền tảng** | Kiến thức dùng để đọc và chứng minh những phần sau | Nắm chắc trước khi đi sâu |
| **C — Cốt lõi nâng cao** | Thường kết hợp trong những lời giải phức tạp | Học theo nhánh ưu tiên |
| **S — Chuyên sâu** | Cần nền toán hoặc cấu trúc dữ liệu tương đối vững | Học khi đã hiểu các tiên quyết |
| **R — Mở rộng hiếm** | Phạm vi hẹp, chi phí học/cài đặt lớn hoặc gần hướng nghiên cứu | Đọc để mở bản đồ, chọn nhánh phù hợp |

Đánh dấu một mục khi có thể giải thích **vì sao đúng, khi nào dùng được, khi nào không dùng được và tốn bao nhiêu tài nguyên**. Biết tên thuật toán là bước làm quen; làm chủ cần hiểu những điều kiện này.

<!-- study-guide:start -->
## Bảng note và bài mẫu để áp dụng

Mỗi **chuyên đề nhỏ** có ba bài ngay dưới danh sách kiến thức: 95 chuyên đề, 285 lượt bài, 243 bài khác nhau. Ba bài tập trung vào những hướng áp dụng tiêu biểu, không bao phủ toàn bộ các mục kiến thức trong một chuyên đề rộng.

- **Trực tiếp:** luyện kỹ thuật đúng chuyên đề. **Bước đệm:** luyện kiến thức tiên quyết. **Một nhánh:** luyện một hướng cụ thể của chuyên đề rộng; cột trọng tâm ghi rõ hướng đó.
- Bắt đầu từ bài 1 và chọn tiếp theo mức sẵn sàng. Thứ tự là gợi ý sư phạm trong từng chuyên đề, không cam kết rating tăng dần hoặc tất cả các bài đều dễ.
- Rating chỉ ghi cho Codeforces theo snapshot chính thức; `—` là chưa có rating CF, không phải độ khó 0. Các template Library Checker vẫn có thể đòi hỏi cài đặt chuyên sâu.
- Sau khi làm, điền **Trạng thái**, **Ghi chú của mình** và bảng note bên dưới: vì sao đúng, điều kiện áp dụng, lỗi, câu hỏi và ngày ôn.
- Cùng một bài xuất hiện ở nhiều chuyên đề để luyện góc nhìn khác. Mỗi lượt có mục tiêu riêng; có thể đọc lại lời giải/code đã viết rồi bổ sung cách tiếp cận mới.
- Với interactive, dùng chế độ luyện có interactor hoặc thiết lập interactor cục bộ theo đề. Các bài Luogu dùng tiêu đề hiển thị tiếng Anh; bảng nguồn lưu cả tiêu đề gốc.

| Công cụ ghi chép | Dùng để làm gì |
| :--- | :--- |
| [CP_Learning_Notes.xlsx](../../CP_Learning_Notes.xlsx) | Sheet **Topic_Notes** có 95 hàng để ghi kiến thức; **Practice_Log** có 285 lượt bài để ghi tiến độ. |
| [CP_Topic_Notes.csv](../../CP_Topic_Notes.csv) | Import database ghi chú chuyên đề vào Notion. |
| [CP_Sample_Problems.csv](../../CP_Sample_Problems.csv) | Import database bài mẫu, có mã chuyên đề để liên kết ghi chú. |
| Bảng trong roadmap này | Ghi trực tiếp vào ô trống khi đọc; import Markdown vào Notion nếu muốn. |

Markdown, Excel và Notion là các bản ghi độc lập, không tự đồng bộ. Bộ sinh giữ bảng note/trạng thái Markdown và các cột tiến độ Excel được hỗ trợ khi tạo lại tại cùng đường dẫn; chỉ số liệu danh mục được cập nhật từ nguồn. Xem [hướng dẫn](../../data/STUDY_README.md).
<!-- study-guide:end -->

## Cách đi qua bản đồ

1. **Khung chung:** 01 → 02 → 03 → 04; tiếp tục 05, 08, 10, 12, 18 và 24.
2. **Nhánh truy vấn:** 05 → 06 → 07 → 09; sau đó chọn persistence, Beats, wavelet, CDQ hoặc cấu trúc nhiều chiều.
3. **Nhánh DP:** 10 → 11; bổ sung 19 → 20 → 21 → 22 khi chuyển sang đếm, hàm sinh và truy hồi.
4. **Nhánh đồ thị/cây:** 12 → 13 → 14; tiếp tục 15, 16, 17 theo mục tiêu. HLD và centroid cần chắc cây tĩnh trước.
5. **Nhánh toán:** 18 → 19 → 20 → 21 → 22; xác suất ở 23 kết hợp DP, đại số tuyến tính và tổ hợp.
6. **Nhánh chuỗi:** 24 → 25; tự động hữu hạn kết hợp DP, đồ thị và ma trận.
7. **Nhánh hình học:** 26 → 27; nên học song song với phép gộp, đường quét và số học chính xác.
8. **Nhánh suy luận:** 28 → 29 → 30; bất biến, cấu trúc đặc biệt và mô hình hóa xuyên suốt toàn bộ roadmap.

Thứ tự số chương phục vụ tra cứu; các tiên quyết cụ thể ở đầu mỗi chương mới quyết định thứ tự học. Một số nhánh R chỉ là phần mở rộng, không phải yêu cầu để học hết phần cốt lõi.

## Mục lục

| Nhóm | Chương |
| :--- | :--- |
| Tư duy và công cụ | [01. Chứng minh và độ phức tạp](#k01) · [02. C++ và mô hình tính toán](#k02) · [03. Mảng, tìm kiếm và biến đổi](#k03) · [04. Greedy và cấu trúc tối ưu](#k04) |
| Cấu trúc dữ liệu | [05. Truy vấn tĩnh và Fenwick](#k05) · [06. Họ Segment Tree](#k06) · [07. Cây cân bằng và truy vấn nhiều chiều](#k07) · [08. Họ DSU](#k08) · [09. Offline, chia căn và chia để trị](#k09) |
| Quy hoạch động | [10. Thiết kế trạng thái](#k10) · [11. Tối ưu DP](#k11) |
| Đồ thị và cây | [12. Cấu trúc đồ thị](#k12) · [13. Đường đi và cây khung](#k13) · [14. Cây tĩnh](#k14) · [15. Cây động](#k15) · [16. Luồng và cặp ghép](#k16) · [17. Đồ thị chuyên sâu](#k17) |
| Toán và đếm | [18. Số học](#k18) · [19. Tổ hợp](#k19) · [20. Đại số tuyến tính](#k20) · [21. Biến đổi và tích chập](#k21) · [22. Đa thức, hàm sinh, truy hồi](#k22) · [23. Xác suất và kỳ vọng](#k23) |
| Chuỗi và hình học | [24. Chuỗi nền tảng](#k24) · [25. Chuỗi chuyên sâu](#k25) · [26. Hình học phẳng](#k26) · [27. Hình học chuyên sâu](#k27) |
| Các nhánh khác | [28. Lý thuyết trò chơi](#k28) · [29. Ngẫu nhiên, tham số nhỏ và thuật toán mũ](#k29) · [30. Mô hình hóa, constructive và interactive](#k30) |
| Tra cứu | [Các chuỗi tiên quyết nên nhớ](#dependencies) · [Các cặp dễ nhầm](#distinctions) · [Nguồn từ Excel và tài liệu mở rộng](#sources) |

<a id="k01"></a>

## 01. Tư duy toán học, chứng minh và độ phức tạp

**Tiên quyết:** đại số phổ thông, mệnh đề và hàm số. **Đích hiểu:** chuyển một trực giác thành phát biểu đủ chặt để chứng minh và đánh giá tài nguyên.

### 01.1. Ngôn ngữ của lập luận — N

- [ ] Mệnh đề, lượng từ ∀/∃, phủ định mệnh đề và sự khác nhau giữa điều kiện cần/đủ.
- [ ] Tập hợp, quan hệ tương đương, thứ tự bộ phận và lớp tương đương.
- [ ] Quy nạp thường, quy nạp mạnh và quy nạp theo cấu trúc cây/đồ thị.
- [ ] Phản chứng, phản đảo, nguyên lý cực hạn và phản ví dụ tối thiểu.
- [ ] Song ánh, đếm đôi, phân hoạch tập đối tượng và nguyên lý bù trừ.
- [ ] Bất biến, đơn biến và thế năng: điều gì được giữ, điều gì tiến triển sau mỗi thao tác.
- [ ] Phân biệt chứng minh đúng đắn, chứng minh dừng và chứng minh tối ưu.

<!-- study:01.1:start -->
<a id="practice-01-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-4A — Watermelon](https://codeforces.com/problemset/problem/4/A) | Bước đệm | Phát biểu điều kiện cần và đủ; xét biên nhỏ nhất. | 800 | Chưa làm |  |
| 2 | [CF-231A — Team](https://codeforces.com/problemset/problem/231/A) | Trực tiếp | Diễn đạt mệnh đề và đếm các đối tượng thỏa điều kiện. | 800 | Chưa làm |  |
| 3 | [CF-1A — Theatre Square](https://codeforces.com/problemset/problem/1/A) | Trực tiếp | Chứng minh công thức làm tròn lên từ giới hạn phủ kín. | 1000 | Chưa làm |  |

<!-- note:01.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:01.1:end -->
<!-- study:01.1:end -->

### 01.2. Phân tích thuật toán — N/C

- [ ] O, Ω, Θ; cận trên, cận dưới, worst-case, average-case và expected-case.
- [ ] Khấu hao bằng aggregate, accounting và potential method; tách khấu hao khỏi kỳ vọng ngẫu nhiên.
- [ ] Tổng điều hòa, tổng cấp số nhân, tổng theo ước và cách đổi thứ tự tổng.
- [ ] Recurrence của chia để trị; recursion tree, Master theorem và trường hợp không dùng được định lý này.
- [ ] Đếm số trạng thái đạt được thay vì chỉ nhân mọi kích thước khai báo.
- [ ] Phân tích output-sensitive, theo số lần giá trị thay đổi hoặc số phần tử thực sự bị xóa.
- [ ] Phân tích theo nhiều tham số N, M, Q, miền giá trị U, số bit B và kích thước đáp án K.
- [ ] Bộ nhớ thực tế: bytes mỗi node, số bản sao, độ sâu stack và chi phí container.

<!-- study:01.2:start -->
<a id="practice-01-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1081 — Common Divisors](https://cses.fi/problemset/task/1081) | Trực tiếp | Đổi thứ tự đếm bội; phân tích tổng điều hòa. | — | Chưa làm |  |
| 2 | [LC-unionfind — Unionfind](https://judge.yosupo.jp/problem/unionfind) | Trực tiếp | Cài DSU và phân biệt cận khấu hao với cận từng thao tác. | — | Chưa làm |  |
| 3 | [CF-86D — Powerful array](https://codeforces.com/problemset/problem/86/D) | Trực tiếp | Phân tích số lần dịch con trỏ và chi phí add/remove của Mo. | 2200 | Chưa làm |  |

<!-- note:01.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:01.2:end -->
<!-- study:01.2:end -->

### 01.3. Những công cụ chứng minh hay tái sử dụng — C/S

- [ ] Exchange argument: đổi một lựa chọn của nghiệm tối ưu mà vẫn giữ tính hợp lệ.
- [ ] Cut-and-paste trong DP, uncrossing và đưa nghiệm về dạng chuẩn.
- [ ] Dominance: khi nào một trạng thái bị trạng thái khác lấn át hoàn toàn.
- [ ] Charging argument, small-to-large và quy tắc mỗi phần tử chỉ bị tính O(log N) lần.
- [ ] Bất đẳng thức Cauchy–Schwarz, AM–GM và Jensen khi đã có điều kiện lồi/lõm.
- [ ] Pigeonhole, parity, gcd invariant và tính liên thông của không gian trạng thái.
- [ ] Lower bound bằng thông tin, đối kháng hoặc số quyết định có thể phân biệt.

<!-- study:01.3:start -->
<a id="practice-01-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1629 — Movie Festival](https://cses.fi/problemset/task/1629) | Trực tiếp | Chứng minh chọn lịch kết thúc sớm bằng exchange argument. | — | Chưa làm |  |
| 2 | [CF-25D — Roads not only in Berland](https://codeforces.com/problemset/problem/25/D) | Trực tiếp | Bất biến số component và số cạnh cần thêm/bỏ. | 1900 | Chưa làm |  |
| 3 | [CSES-1644 — Maximum Subarray Sum II](https://cses.fi/problemset/task/1644) | Trực tiếp | Dominance và chứng minh mỗi chỉ số vào/ra deque tối đa một lần. | — | Chưa làm |  |

<!-- note:01.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:01.3:end -->
<!-- study:01.3:end -->

**Tài liệu:** [USACO Guide — Complexity](https://usaco.guide/bronze/time-comp), [CF — Collection of little techniques](https://codeforces.com/blog/entry/100910). Bài CF nằm ở X1, `document!8`; mục nguồn cuối file giải thích ký hiệu X1/X2.

<a id="k02"></a>

## 02. C++, số học máy và mô hình tính toán

**Tiên quyết:** 01 và cú pháp C++ cơ bản. **Đích hiểu:** biết mô hình tài nguyên mà lời giải đang dựa vào và tránh sai khác giữa toán học với máy tính.

### 02.1. Kiểu dữ liệu và tính đúng đắn — N

- [ ] Signed/unsigned, integer promotion, ép kiểu trước phép nhân và giới hạn `long long`/`__int128`.
- [ ] Signed integer overflow, dịch bit ngoài miền và những dạng undefined behavior thường gặp.
- [ ] Chia nguyên âm, modulo âm, floor division và ceil division đúng cho từng miền dấu.
- [ ] Giá trị vô cực có khoảng an toàn; kiểm tra trước phép cộng khoảng cách/cost.
- [ ] So sánh phân số bằng nhân chéo với kiểu số đủ rộng hoặc Euclid/continued fractions khi cần.
- [ ] Sai số dấu phẩy động, cancellation, absolute/relative tolerance và tính ổn định số.
- [ ] Comparator phải thỏa strict weak ordering; dùng epsilon tùy tiện trong sort có thể phá điều kiện này.

<!-- study:02.1:start -->
<a id="practice-02-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-many_aplusb_128bit — Many A + B (128 bit)](https://judge.yosupo.jp/problem/many_aplusb_128bit) | Trực tiếp | Đọc/ghi và cộng số nguyên 128-bit. | — | Chưa làm |  |
| 2 | [CSES-1620 — Factory Machines](https://cses.fi/problemset/task/1620) | Trực tiếp | Tránh tràn tổng sản lượng và phép nhân khi kiểm tra nhị phân. | — | Chưa làm |  |
| 3 | [CSES-2189 — Point Location Test](https://cses.fi/problemset/task/2189) | Trực tiếp | Cross product chính xác, không dùng epsilon cho tọa độ nguyên. | — | Chưa làm |  |

<!-- note:02.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:02.1:end -->
<!-- study:02.1:end -->

### 02.2. STL và tổ chức bộ nhớ — N/C

- [ ] Độ phức tạp, iterator invalidation và hành vi của vector, deque, set, multiset, map, heap.
- [ ] Chọn flat array, adjacency list, edge list hay compressed sparse row theo thao tác.
- [ ] Dùng node pool và chỉ số thay con trỏ; reserve, locality và tái sử dụng vùng nhớ.
- [ ] Stack recursion và DFS lặp; giới hạn stack phụ thuộc môi trường chạy.
- [ ] `unordered_map`: kỳ vọng, collision, custom hash và trường hợp nên dùng sort/map.
- [ ] Coordinate compression kết hợp vector thay map khi đọc được toàn bộ khóa.
- [ ] Policy-based order statistic tree: rank/kth, xử lý phần tử trùng bằng cặp `(value,id)`.

<!-- study:02.2:start -->
<a id="practice-02-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1091 — Concert Tickets](https://cses.fi/problemset/task/1091) | Trực tiếp | Multiset, upper_bound và xóa đúng một phần tử trùng. | — | Chưa làm |  |
| 2 | [LC-associative_array — Associative Array](https://judge.yosupo.jp/problem/associative_array) | Trực tiếp | Map/hash map với khóa lớn; cân nhắc độ phức tạp và bộ nhớ. | — | Chưa làm |  |
| 3 | [LC-ordered_set — Ordered Set](https://judge.yosupo.jp/problem/ordered_set) | Trực tiếp | Predecessor/successor, rank và kth trên tập có thứ tự. | — | Chưa làm |  |

<!-- note:02.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:02.2:end -->
<!-- study:02.2:end -->

### 02.3. Bit và xử lý theo word — C/S

- [ ] Popcount, ctz/clz, lowbit; kiểm tra tiền điều kiện của builtin với giá trị 0.
- [ ] Duyệt submask, supermask, mask theo số bit và Gray code.
- [ ] Bitset DP: shift/OR/AND và phân tích theo số word `ceil(N/w)`.
- [ ] Dynamic bitset, chia block bit và tránh sao chép toàn bộ bitset mỗi vòng.
- [ ] Bit-parallel reachability, Gaussian elimination trên F₂ và ma trận boolean.
- [ ] Chia các nguồn thành lô bit để giảm bộ nhớ thay vì lưu ma trận reachability đầy đủ.
- [ ] Broadword/SWAR và SIMD — R: hiểu thao tác song song theo word trước khi dùng tối ưu phụ thuộc máy.

<!-- study:02.3:start -->
<a id="practice-02-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1745 — Money Sums](https://cses.fi/problemset/task/1745) | Trực tiếp | Bitset shift/OR cho tập tổng có thể đạt. | — | Chưa làm |  |
| 2 | [LC-matrix_product_mod_2 — Matrix Product (Mod 2)](https://judge.yosupo.jp/problem/matrix_product_mod_2) | Trực tiếp | Tích vô hướng theo word bằng AND và popcount parity. | — | Chưa làm |  |
| 3 | [LC-system_of_linear_equations_mod_2 — System of Linear Equations (Mod 2)](https://judge.yosupo.jp/problem/system_of_linear_equations_mod_2) | Trực tiếp | Khử Gauss F2 bằng XOR theo các word. | — | Chưa làm |  |

<!-- note:02.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:02.3:end -->
<!-- study:02.3:end -->

**Tài liệu:** [CF — Bitset tutorial](https://codeforces.com/blog/entry/73558), [CF — Collection of little techniques](https://codeforces.com/blog/entry/100910). Các link này có trong X1/X2; phần chuyên biệt word-level là nhánh đọc mở rộng.

<a id="k03"></a>

## 03. Mảng, tìm kiếm, sắp xếp và biến đổi biểu diễn

**Tiên quyết:** 01–02. **Đích hiểu:** nhận diện thứ tự, tính đơn điệu và phép biến đổi giúp giảm số chiều hoặc số lần tính.

### 03.1. Tổng tích lũy và rời rạc hóa — N/C

- [ ] Prefix/suffix sum 1D, 2D; inclusion–exclusion khi lấy tổng hình chữ nhật.
- [ ] Difference array, cập nhật hình chữ nhật và tích phân rời rạc nhiều lần.
- [ ] Prefix XOR, parity prefix và đếm cặp prefix thỏa một quan hệ.
- [ ] Prefix theo trọng số, theo chỉ số và biến đổi biểu thức truy vấn thành vài loại tổng.
- [ ] Nén tọa độ giữ thứ tự; nén có trọng số độ dài khi tính diện tích/khoảng cách.
- [ ] Tách đóng/mở của khoảng, half-open interval và sự kiện đồng tọa độ.
- [ ] Gom những gcd/AND/OR khác nhau của các đoạn kết thúc tại một vị trí; chứng minh cận số nhóm.

<!-- study:03.1:start -->
<a id="practice-03-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1646 — Static Range Sum Queries](https://cses.fi/problemset/task/1646) | Trực tiếp | Prefix sum và biên truy vấn 1-based. | — | Chưa làm |  |
| 2 | [CSES-1652 — Forest Queries](https://cses.fi/problemset/task/1652) | Trực tiếp | Prefix sum 2D và bù trừ bốn góc. | — | Chưa làm |  |
| 3 | [CF-1398C — Good Subarrays](https://codeforces.com/problemset/problem/1398/C) | Trực tiếp | Biến đổi điều kiện đoạn thành đếm cặp prefix bằng nhau. | 1600 | Chưa làm |  |

<!-- note:03.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:03.1:end -->
<!-- study:03.1:end -->

### 03.2. Hai con trỏ và cấu trúc đơn điệu — N/C

- [ ] Hai con trỏ trên mảng sắp xếp; lưu chỉ số gốc khi biến đổi thứ tự.
- [ ] Sliding window với điều kiện duy trì được khi thêm/xóa; chứng minh con trỏ không lùi.
- [ ] Phân biệt cửa sổ tổng trên số dương, không âm và mảng có số âm.
- [ ] Monotonic stack: previous/next smaller/greater; quy tắc xử lý phần tử bằng nhau.
- [ ] Đóng góp của một phần tử khi là min/max; phá hòa để mỗi đoạn được tính đúng một lần.
- [ ] Monotonic deque, min-queue hai stack và cửa sổ có giới hạn độ dài.
- [ ] Histogram, Cartesian tree và liên hệ giữa stack đơn điệu với RMQ.

<!-- study:03.2:start -->
<a id="practice-03-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1640 — Sum of Two Values](https://cses.fi/problemset/task/1640) | Trực tiếp | Hai con trỏ sau sắp xếp, giữ chỉ số ban đầu. | — | Chưa làm |  |
| 2 | [CSES-1645 — Nearest Smaller Values](https://cses.fi/problemset/task/1645) | Trực tiếp | Monotonic stack và chính sách xử lý giá trị bằng nhau. | — | Chưa làm |  |
| 3 | [CSES-1644 — Maximum Subarray Sum II](https://cses.fi/problemset/task/1644) | Trực tiếp | Deque trên prefix sum với cửa sổ độ dài cho phép. | — | Chưa làm |  |

<!-- note:03.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:03.2:end -->
<!-- study:03.2:end -->

### 03.3. Tìm kiếm và sắp xếp — N/C

- [ ] Lower/upper bound, binary search giá trị đầu/cuối thỏa mãn và invariant của hai đầu.
- [ ] Binary search on answer; xây dựng predicate và chứng minh đơn điệu.
- [ ] Binary lifting để tìm vị trí đầu tiên/kth khi đã có cấu trúc tổng hợp.
- [ ] Binary search trên số thực: số vòng lặp, sai số và ý nghĩa của nghiệm gần đúng.
- [ ] Ternary search chỉ khi có đơn đỉnh; discrete convexity và so sánh giá trị lân cận.
- [ ] Counting/radix sort khi miền khóa phù hợp; stable sorting và sort theo nhiều tiêu chí.
- [ ] Selection/quickselect, `nth_element`; phân biệt kth selection với sắp xếp toàn bộ.
- [ ] Inversion counting bằng merge sort/Fenwick; thứ tự yếu và phần tử trùng.

<!-- study:03.3:start -->
<a id="practice-03-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-706B — Interesting drink](https://codeforces.com/problemset/problem/706/B) | Trực tiếp | Upper_bound để đếm số phần tử không vượt một ngưỡng. | 1100 | Chưa làm |  |
| 2 | [CSES-1620 — Factory Machines](https://cses.fi/problemset/task/1620) | Trực tiếp | Binary search on answer với predicate đơn điệu. | — | Chưa làm |  |
| 3 | [CF-780B — The Meeting Place Cannot Be Changed](https://codeforces.com/problemset/problem/780/B) | Trực tiếp | Tối ưu hàm một chiều lồi; so sánh ternary với feasibility search. | 1600 | Chưa làm |  |

<!-- note:03.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:03.3:end -->
<!-- study:03.3:end -->

**Tài liệu:** [VNOI — Rời rạc hóa](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/trick/Roi-rac-hoa-va-ung-dung.md), [CF — Cartesian tree](https://codeforces.com/blog/entry/112664), [CF — Binary lifting trên BIT](https://codeforces.com/blog/entry/61364).

<a id="k04"></a>

## 04. Greedy, cấu trúc nghiệm tối ưu và quan hệ thứ tự

**Tiên quyết:** 01, 03; bổ sung 12 khi học đồ thị. **Đích hiểu:** biết tính chất nào cho phép quyết định cục bộ và vì sao phản ví dụ phá một greedy sai.

### 04.1. Họ lập luận greedy — N/C

- [ ] Exchange argument, stays-ahead argument và chọn quyết định không làm mất nghiệm tối ưu.
- [ ] Sắp xếp bằng so sánh hai phần tử kề nhau trong hàm mục tiêu; kiểm tra tính bắc cầu của comparator.
- [ ] Lập lịch đoạn không giao nhau, deadline, thời lượng và trọng số; phân biệt các biến thể.
- [ ] Heap để sửa quyết định đã chọn; chọn tập tối ưu khi tăng dần một ràng buộc.
- [ ] Greedy theo cực trị: chọn min/max, ghép hai đầu, loại lựa chọn bị dominance.
- [ ] Huffman/optimal merge và điều kiện của lập luận gộp hai trọng số nhỏ nhất.
- [ ] Tiêu chuẩn greedy cho một hệ tiền tệ; không suy từ vài ví dụ sang hệ bất kỳ.

<!-- study:04.1:start -->
<a id="practice-04-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1629 — Movie Festival](https://cses.fi/problemset/task/1629) | Trực tiếp | Greedy theo thời điểm kết thúc và chứng minh trao đổi. | — | Chưa làm |  |
| 2 | [CSES-1630 — Tasks and Deadlines](https://cses.fi/problemset/task/1630) | Trực tiếp | Sắp xếp thứ tự công việc bằng so sánh hai phần tử kề. | — | Chưa làm |  |
| 3 | [CSES-1164 — Room Allocation](https://cses.fi/problemset/task/1164) | Trực tiếp | Greedy + heap, tái sử dụng phòng và điều kiện giao biên. | — | Chưa làm |  |

<!-- note:04.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:04.1:end -->
<!-- study:04.1:end -->

### 04.2. Cấu trúc tổ hợp phía sau greedy — C/S/R

- [ ] Partial order, chain, antichain và chuyển một quan hệ sang DAG.
- [ ] Matroid — S: tập độc lập, tính di truyền và tính trao đổi.
- [ ] Graphic/partition/linear matroid; vì sao greedy theo trọng số đúng trên matroid.
- [ ] Matroid intersection — R: đồ thị trao đổi và đường tăng; greedy từng bước không đủ.
- [ ] Polymatroid/submodularity — R: nhận diện hàm tập hợp có lợi ích cận biên giảm.
- [ ] Submodular minimization/maximization — R: phân biệt bài chính xác với bảo đảm xấp xỉ.
- [ ] Uncrossing, laminar family và đưa các ràng buộc giao nhau về dạng lồng nhau.

<!-- study:04.2:start -->
<a id="practice-04-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1675 — Road Reparation](https://cses.fi/problemset/task/1675) | Trực tiếp | Graphic matroid: Kruskal chọn cạnh giữ tính độc lập. | — | Chưa làm |  |
| 2 | [CF-891C — Envy](https://codeforces.com/problemset/problem/891/C) | Trực tiếp | Kiểm tra tập cạnh có thể cùng nằm trong một MST. | 2300 | Chưa làm |  |
| 3 | [CF-1284G — Seollal](https://codeforces.com/problemset/problem/1284/G) | Một nhánh | Nhánh chuyên sâu: mô hình spanning tree có ràng buộc bằng matroid intersection. | 3300 | Chưa làm |  |

<!-- note:04.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:04.2:end -->
<!-- study:04.2:end -->

**Tài liệu:** [CF — Matroid intersection](https://codeforces.com/blog/entry/69287); [CP-Algorithms — Scheduling](https://cp-algorithms.com/schedules/schedule_one_machine.html). Với các nhánh R, ưu tiên hiểu định nghĩa và giới hạn trước khi học thuật toán đầy đủ.

<a id="k05"></a>

## 05. Truy vấn tĩnh, phép gộp và Fenwick Tree

**Tiên quyết:** 03 và khái niệm phép toán hai ngôi. **Đích hiểu:** chọn cấu trúc từ các tính chất đại số của phép gộp.

### 05.1. Đại số của truy vấn — N/C

- [ ] Associativity, identity và monoid; commutativity là tính chất khác.
- [ ] Inverse/group: vì sao prefix subtraction phù hợp tổng nhưng không phù hợp minimum tùy ý.
- [ ] Idempotence: `min(x,x)=x`; vì sao sparse table chồng hai đoạn vẫn đúng với min/gcd.
- [ ] Aggregate có hướng: nối chuỗi/nhân ma trận không được tự ý đảo thứ tự.
- [ ] Lưu hai chiều của aggregate để trả lời truy vấn đường đi có hướng trên cây.
- [ ] Monoid action: cách một phép cập nhật tác động lên thông tin đoạn.

<!-- study:05.1:start -->
<a id="practice-05-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-queue_operate_all_composite — Queue Operate All Composite](https://judge.yosupo.jp/problem/queue_operate_all_composite) | Trực tiếp | Phép hợp thành không giao hoán và aggregate trong queue. | — | Chưa làm |  |
| 2 | [LC-point_set_range_composite — Point Set Range Composite](https://judge.yosupo.jp/problem/point_set_range_composite) | Trực tiếp | Định nghĩa monoid hàm affine, giữ thứ tự khi query. | — | Chưa làm |  |
| 3 | [LC-range_affine_range_sum — Range Affine Range Sum](https://judge.yosupo.jp/problem/range_affine_range_sum) | Trực tiếp | Monoid action: tác động affine lên sum và độ dài đoạn. | — | Chưa làm |  |

<!-- note:05.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:05.1:end -->
<!-- study:05.1:end -->

### 05.2. Cấu trúc tĩnh — C/S

- [ ] Sparse table chuẩn; tiền xử lý O(N log N), truy vấn O(1) cho phép gộp idempotent.
- [ ] Disjoint sparse table cho phép gộp kết hợp không cần idempotence.
- [ ] Cartesian tree chuyển RMQ thành LCA và chiều chuyển ngược.
- [ ] Euler walk + RMQ độ sâu; bài RMQ đặc biệt ±1.
- [ ] Micro/macro decomposition và Four Russians — S/R: tận dụng số mẫu block nhỏ.
- [ ] Fischer–Heun/Farach-Colton–Bender — R: ý tưởng RMQ/LCA tuyến tính tiền xử lý, hằng số truy vấn.

<!-- study:05.2:start -->
<a id="practice-05-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1647 — Static Range Minimum Queries](https://cses.fi/problemset/task/1647) | Trực tiếp | RMQ tĩnh bằng sparse table, dựa vào idempotence. | — | Chưa làm |  |
| 2 | [LC-staticrmq — Static RMQ](https://judge.yosupo.jp/problem/staticrmq) | Trực tiếp | Cùng bài toán RMQ với bộ kiểm tra và giới hạn khác. | — | Chưa làm |  |
| 3 | [LC-cartesian_tree — Cartesian Tree](https://judge.yosupo.jp/problem/cartesian_tree) | Trực tiếp | Dựng Cartesian tree, liên hệ stack đơn điệu với RMQ. | — | Chưa làm |  |

<!-- note:05.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:05.2:end -->
<!-- study:05.2:end -->

### 05.3. Fenwick và các biến thể — N/C/S

- [ ] Point add/prefix sum và giải thích block được quản lý bởi lowbit.
- [ ] Khởi tạo Fenwick tuyến tính khi phép gộp và thứ tự cập nhật phù hợp.
- [ ] Range add/point query bằng mảng hiệu.
- [ ] Hai Fenwick cho range add/range sum; suy công thức thay vì nhớ dấu.
- [ ] Tìm kth bằng binary lifting khi tần suất không âm, tổng prefix đơn điệu.
- [ ] Fenwick 2D/3D; 2D BIT offline có nén tọa độ riêng trong mỗi node.
- [ ] Fenwick cho prefix min trong mô hình cập nhật hạn chế; không coi đây là RMQ động tổng quát.
- [ ] Fenwick lưu vector/monoid phức tạp và chi phí thực tế của một lần gộp.

<!-- study:05.3:start -->
<a id="practice-05-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-point_add_range_sum — Point Add Range Sum](https://judge.yosupo.jp/problem/point_add_range_sum) | Trực tiếp | Fenwick point add/prefix sum, thống nhất biên đoạn. | — | Chưa làm |  |
| 2 | [CSES-1648 — Dynamic Range Sum Queries](https://cses.fi/problemset/task/1648) | Trực tiếp | Đổi point set thành delta trước khi cập nhật Fenwick. | — | Chưa làm |  |
| 3 | [CSES-1739 — Forest Queries II](https://cses.fi/problemset/task/1739) | Trực tiếp | Fenwick 2D với point toggle và rectangle sum. | — | Chưa làm |  |

<!-- note:05.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:05.3:end -->
<!-- study:05.3:end -->

**Tài liệu:** [CF — Searching BIT in O(log N)](https://codeforces.com/blog/entry/61364), [VNOI — RMQ](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/rmq.md), [CP-Algorithms — Fenwick](https://cp-algorithms.com/data_structures/fenwick.html).

<a id="k06"></a>

## 06. Segment Tree và những cấu trúc phát triển từ nó

**Tiên quyết:** 05, đệ quy và phân tích khấu hao ở 01. **Đích hiểu:** thiết kế thông tin node, phép gộp và tag từ yêu cầu truy vấn.

### 06.1. Segment Tree chuẩn và lazy — N/C

- [ ] Point update/range query; cây đệ quy và iterative segment tree.
- [ ] Node lưu nhiều thống kê: sum, min/max, count, prefix/suffix/best hoặc ma trận chuyển.
- [ ] Segment tree walking: tìm vị trí đầu/cuối thỏa một predicate trên aggregate.
- [ ] Lazy add, assign, affine transform; thành phần `new ∘ old` phải theo đúng thứ tự thời gian.
- [ ] Độ dài đoạn trong phép update sum; identity tag và tag không tồn tại.
- [ ] Range reverse và aggregate có hướng; đổi chiều không chỉ đổi giá trị tổng.
- [ ] Tính đóng của thông tin node dưới update: khi không đủ thông tin phải đổi cấu trúc hoặc đi sâu.

<!-- study:06.1:start -->
<a id="practice-06-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1649 — Dynamic Range Minimum Queries](https://cses.fi/problemset/task/1649) | Trực tiếp | Point set/range minimum và phần tử trung hòa. | — | Chưa làm |  |
| 2 | [CSES-1143 — Hotel Queries](https://cses.fi/problemset/task/1143) | Trực tiếp | Đi trên segment tree tìm vị trí đầu tiên đủ sức chứa. | — | Chưa làm |  |
| 3 | [LC-range_affine_range_sum — Range Affine Range Sum](https://judge.yosupo.jp/problem/range_affine_range_sum) | Trực tiếp | Hợp thành lazy affine đúng thứ tự thời gian. | — | Chưa làm |  |

<!-- note:06.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:06.1:end -->
<!-- study:06.1:end -->

### 06.2. Persistence, sparse tree và hợp nhất — C/S

- [ ] Path copying, số node sinh thêm và chia sẻ subtree bất biến.
- [ ] Partial/full persistence; version tree và sự khác nhau với rollback.
- [ ] Persistent frequency tree: hiệu hai prefix để truy vấn phân bố trên đoạn.
- [ ] Persistent lazy propagation: tránh sửa tag/nút đang được nhiều phiên bản chia sẻ.
- [ ] Dynamic/implicit segment tree trên miền tọa độ lớn; nén offline là lựa chọn khác.
- [ ] Merge hai segment tree theo miền giá trị; phân tích tổng số node bị duyệt/hủy.
- [ ] Split theo khóa hoặc theo số lượng; quản lý ownership khi vừa merge vừa persistence.
- [ ] Segment tree of vectors/sets/Fenwick; cân nhắc O(N log N) hoặc cao hơn về bộ nhớ.

<!-- study:06.2:start -->
<a id="practice-06-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1737 — Range Queries and Copies](https://cses.fi/problemset/task/1737) | Trực tiếp | Path copying, sao chép phiên bản mà không nhân đôi toàn cây. | — | Chưa làm |  |
| 2 | [LC-range_kth_smallest — Range Kth Smallest](https://judge.yosupo.jp/problem/range_kth_smallest) | Trực tiếp | Persistent frequency tree; hiệu hai prefix để tìm kth. | — | Chưa làm |  |
| 3 | [LC-persistent_range_affine_range_sum — Persistent Range Affine Range Sum](https://judge.yosupo.jp/problem/persistent_range_affine_range_sum) | Trực tiếp | Persistence kết hợp lazy, tránh sửa node đang chia sẻ. | — | Chưa làm |  |

<!-- note:06.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:06.2:end -->
<!-- study:06.2:end -->

### 06.3. Beats, lịch sử và cập nhật giảm độ phức tạp — S/R

- [ ] Range chmin: giữ max lớn nhất, max thứ nhì, số lần xuất hiện max và sum.
- [ ] Điều kiện cập nhật trực tiếp `second_max < x < max`; các trường hợp khác phải xử lý riêng.
- [ ] Kết hợp chmin/chmax/add/sum; giữ nhất quán cực trị hai phía và tag.
- [ ] Potential/entropy argument; không gán O(log N) worst-case cho từng thao tác Beats tổng quát.
- [ ] Range modulo, sqrt, division: dùng việc giá trị giảm nhanh để giới hạn tổng số lần đi sâu.
- [ ] Historical max/min và tag lịch sử — R: tách giá trị hiện tại khỏi cực trị từng đạt.
- [ ] Segment tree cho sự kiện theo thời gian: node chứa thao tác đang có hiệu lực trong khoảng đó.
- [ ] Segment tree graph: thêm cạnh điểm→đoạn/đoạn→điểm bằng O(log N) cạnh đại diện.

<!-- study:06.3:start -->
<a id="practice-06-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-438D — The Child and Sequence](https://codeforces.com/problemset/problem/438/D) | Một nhánh | Range modulo với cập nhật giảm giá trị và phân tích khấu hao. | 2300 | Chưa làm |  |
| 2 | [CF-920F — SUM and REPLACE](https://codeforces.com/problemset/problem/920/F) | Một nhánh | Số ước làm giá trị ổn định nhanh; bỏ qua đoạn đã ổn định. | 2000 | Chưa làm |  |
| 3 | [LC-range_chmin_chmax_add_range_sum — Range Chmin Chmax Add Range Sum](https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum) | Trực tiếp | Beats đầy đủ: extrema thứ nhì, số lượng extrema và lazy add. | — | Chưa làm |  |

<!-- note:06.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:06.3:end -->
<!-- study:06.3:end -->

**Tài liệu:** [VNOI — Segment Tree](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/segment-tree-basic.md), [CF — Segment Tree Beats](https://codeforces.com/blog/entry/57319?locale=en), [CP-Algorithms — Segment Tree](https://cp-algorithms.com/data_structures/segment_tree.html).

<a id="k07"></a>

## 07. Cây cân bằng, cấu trúc thứ tự và truy vấn nhiều chiều

**Tiên quyết:** 02, 05–06; xác suất cơ bản cho randomized tree. **Đích hiểu:** phân biệt cây theo khóa, cây theo vị trí và cây theo miền giá trị.

### 07.1. Balanced BST và sequence tree — C/S

- [ ] BST invariant; rotation thay đổi hình dạng mà giữ inorder.
- [ ] Treap theo khóa: priority ngẫu nhiên, split/merge và độ phức tạp kỳ vọng.
- [ ] Implicit treap: vị trí tính từ subtree size, cắt/dán/đảo đoạn và lazy tag.
- [ ] Splay: zig/zig-zig/zig-zag, access lemma và cận khấu hao.
- [ ] Augmented BST: subtree sum/min/max/hash và cập nhật sau rotation.
- [ ] Cartesian tree từ mảng priority; phân biệt với randomized treap.
- [ ] AVL/red-black/scapegoat tree — S/R: cơ chế cân bằng, worst-case hay amortized.
- [ ] Skip list — S: nhiều tầng liên kết ngẫu nhiên, search/insert/delete kỳ vọng O(log N); khác cây cân bằng bằng rotation.
- [ ] Rope, finger tree và cấu trúc sequence chuyên biệt — R: mục tiêu thiết kế và phạm vi sử dụng.

<!-- study:07.1:start -->
<a id="practice-07-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-ordered_set — Ordered Set](https://judge.yosupo.jp/problem/ordered_set) | Trực tiếp | Treap theo khóa và subtree size cho rank/kth. | — | Chưa làm |  |
| 2 | [LC-range_reverse_range_sum — Range Reverse Range Sum](https://judge.yosupo.jp/problem/range_reverse_range_sum) | Trực tiếp | Implicit treap, split/merge và lazy reverse. | — | Chưa làm |  |
| 3 | [LC-dynamic_sequence_range_affine_range_sum — Dynamic Sequence Range Affine Range Sum](https://judge.yosupo.jp/problem/dynamic_sequence_range_affine_range_sum) | Trực tiếp | Sequence tree với chèn/xóa, reverse và affine update. | — | Chưa làm |  |

<!-- note:07.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:07.1:end -->
<!-- study:07.1:end -->

### 07.2. Truy vấn thứ tự trên đoạn — C/S

- [ ] Merge sort tree: đếm ≤x trên đoạn; lưu vector đã sort ở mỗi node.
- [ ] Wavelet tree/wavelet matrix: rank/select/kth/range frequency trên miền giá trị.
- [ ] Persistent segment tree và wavelet: so sánh tiền xử lý, bộ nhớ và loại update.
- [ ] Fractional cascading: tái dùng vị trí binary search giữa các danh sách liên quan.
- [ ] Range majority và heavy hitters: phân biệt tìm ứng viên với xác minh số lần xuất hiện.
- [ ] MEX tĩnh/động; last occurrence, tập giá trị thiếu, chia block và segment tree.

<!-- study:07.2:start -->
<a id="practice-07-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-static_range_frequency — Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) | Trực tiếp | Làm quen truy vấn tần suất bằng danh sách vị trí đã sort. | — | Chưa làm |  |
| 2 | [LC-range_kth_smallest — Range Kth Smallest](https://judge.yosupo.jp/problem/range_kth_smallest) | Trực tiếp | Wavelet tree/matrix hoặc persistent tree để query thứ tự. | — | Chưa làm |  |
| 3 | [LC-static_range_mode_query — Static Range Mode Query](https://judge.yosupo.jp/problem/static_range_mode_query) | Một nhánh | Nhánh range mode; so sánh với mô hình truy vấn kth. | — | Chưa làm |  |

<!-- note:07.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:07.2:end -->
<!-- study:07.2:end -->

### 07.3. Từ 1D sang 2D và cao hơn — S/R

- [ ] Orthogonal range counting/sum; rectangle query thành prefix dominance bằng inclusion–exclusion.
- [ ] Sweep một trục + Fenwick/segment tree trên trục còn lại.
- [ ] Range tree, Fenwick of vectors và cấu trúc nén offline theo từng node.
- [ ] KD-tree: bounding box, branch-and-bound; cận worst-case có thể xấu dù dữ liệu thực tế chạy tốt.
- [ ] Persistent sweep: lưu phiên bản theo trục thời gian/tọa độ thứ nhất.
- [ ] ODT/Chtholly tree: thao tác trên các đoạn hằng; thiếu cận tốt cho cập nhật đối kháng tổng quát.

<!-- study:07.3:start -->
<a id="practice-07-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-rectangle_sum — Rectangle Sum](https://judge.yosupo.jp/problem/rectangle_sum) | Trực tiếp | Truy vấn 2D tĩnh bằng sweep, range tree hoặc persistence. | — | Chưa làm |  |
| 2 | [LC-point_add_rectangle_sum — Point Add Rectangle Sum](https://judge.yosupo.jp/problem/point_add_rectangle_sum) | Trực tiếp | 2D Fenwick có nén offline hoặc cấu trúc lồng nhau. | — | Chưa làm |  |
| 3 | [LC-dynamic_point_set_rectangle_affine_rectangle_sum — Dynamic Point Rectangle Affine Rectangle Sum](https://judge.yosupo.jp/problem/dynamic_point_set_rectangle_affine_rectangle_sum) | Một nhánh | Nhánh nâng cao: cập nhật affine trên hình chữ nhật và tập điểm động. | — | Chưa làm |  |

<!-- note:07.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:07.3:end -->
<!-- study:07.3:end -->

### 07.4. Meldable heap — C/S

- [ ] Phân biệt binary heap trong array với heap hỗ trợ merge hai tập hiệu quả.
- [ ] Leftist heap: null-path length/rank và invariant giới hạn độ dài nhánh phải.
- [ ] Skew heap: self-adjusting merge và phân tích khấu hao thay cho rank cố định.
- [ ] Randomized meldable heap: chọn nhánh ngẫu nhiên khi merge; độ phức tạp theo kỳ vọng.
- [ ] Lazy offset của toàn heap, xóa root và ghép heap của các subtree.
- [ ] Persistent meldable heap: path copying trong merge và tránh sửa tag của node đang chia sẻ.

<!-- study:07.4:start -->
<a id="practice-07-4"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LG-P3377 — Meldable Heap 1 (Leftist Heap)](https://www.luogu.com.cn/problem/P3377) | Trực tiếp | Template leftist heap: meld và pop minimum. | — | Chưa làm |  |
| 2 | [LG-P1456 — Monkey King](https://www.luogu.com.cn/problem/P1456) | Trực tiếp | Merge hai nhóm heap sau khi sửa phần tử lớn nhất. | — | Chưa làm |  |
| 3 | [CF-671D — Roads in Yusland](https://codeforces.com/problemset/problem/671/D) | Trực tiếp | Meldable heap + lazy offset trong xử lý bottom-up trên cây. | 2900 | Chưa làm |  |

<!-- note:07.4:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:07.4:end -->
<!-- study:07.4:end -->

### 07.5. Binary trie và thứ tự theo bit — C/S

- [ ] Trie số nguyên theo bit, maximum/minimum XOR và quyết định tham lam từ bit cao.
- [ ] Đếm phần tử có `x XOR value < K`; tách nhánh bằng prefix đã nhỏ hơn hay còn bằng.
- [ ] Persistent binary trie cho range XOR query bằng hiệu tần suất giữa các phiên bản.
- [ ] XOR lazy mask toàn tập và ảnh hưởng lên thứ tự kth; thứ tự số khác thứ tự theo trie trước biến đổi.
- [ ] Compressed binary trie/Patricia trie — S/R: nén nhánh một con, giữ ý nghĩa của vị trí bit phân nhánh.

<!-- study:07.5:start -->
<a id="practice-07-5"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-set_xor_min — Set Xor-Min](https://judge.yosupo.jp/problem/set_xor_min) | Trực tiếp | Binary trie, đếm ở node để insert/erase và minimum XOR. | — | Chưa làm |  |
| 2 | [CF-706D — Vasiliy's Multiset](https://codeforces.com/problemset/problem/706/D) | Trực tiếp | Multiset số nguyên và maximum XOR với phần tử trùng. | 1800 | Chưa làm |  |
| 3 | [CF-817E — Choosing The Commander](https://codeforces.com/problemset/problem/817/E) | Trực tiếp | Đếm phần tử có XOR nhỏ hơn K bằng rẽ nhánh theo bit. | 2000 | Chưa làm |  |

<!-- note:07.5:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:07.5:end -->
<!-- study:07.5:end -->

**Tài liệu:** [CF — Cartesian tree](https://codeforces.com/blog/entry/112664), [CP-Algorithms — Treap](https://cp-algorithms.com/data_structures/treap.html), [CF — Tổng mục cấu trúc truy vấn](https://codeforces.com/blog/entry/91363).

<a id="k08"></a>

## 08. DSU, quan hệ có trọng số và lịch sử liên thông

**Tiên quyết:** 12.1 để hiểu liên thông; 01, 02 và cây cơ bản. **Đích hiểu:** phân biệt cấu trúc quản lý tập, kỹ thuật gộp dữ liệu và cây lưu lịch sử hợp nhất.

### 08.1. DSU chuẩn và mở rộng — N/C

- [ ] Path compression + union by size/rank; đại diện không nhất thiết là phần tử nhỏ nhất.
- [ ] Metadata của component: size, sum, min/max, số cạnh và số chu trình độc lập.
- [ ] DSU với parity để biểu diễn quan hệ màu/khác màu.
- [ ] Weighted/potential DSU: lưu hiệu từ node đến parent, cộng dồn khi nén đường.
- [ ] Nhận biết mâu thuẫn khi thêm một phương trình quan hệ vào component đã liên thông.
- [ ] Next-unprocessed pointer/DSU skipping: bỏ qua phần tử đã xử lý trong một số mô hình một chiều.
- [ ] Small-to-large không đồng nghĩa với path compression; chi phí còn phụ thuộc container được gộp.

<!-- study:08.1:start -->
<a id="practice-08-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-unionfind — Unionfind](https://judge.yosupo.jp/problem/unionfind) | Trực tiếp | Path compression + union by size. | — | Chưa làm |  |
| 2 | [LC-unionfind_with_potential — Unionfind with Potential](https://judge.yosupo.jp/problem/unionfind_with_potential) | Trực tiếp | Lưu hiệu giá trị theo parent và phát hiện mâu thuẫn. | — | Chưa làm |  |
| 3 | [LC-unionfind_with_potential_non_commutative_group — Unionfind with Potential (Non-Commutative Group)](https://judge.yosupo.jp/problem/unionfind_with_potential_non_commutative_group) | Một nhánh | Potential DSU trên nhóm không giao hoán; giữ đúng thứ tự hợp thành. | — | Chưa làm |  |

<!-- note:08.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:08.1:end -->
<!-- study:08.1:end -->

### 08.2. Rollback và persistence — C/S

- [ ] Rollback DSU: lưu những trường bị đổi, snapshot kích thước history rồi hoàn tác.
- [ ] Thông thường dùng union by size và không path compression để giữ chi phí rollback dễ kiểm soát.
- [ ] Rollback parity/potential DSU; cả bộ đếm mâu thuẫn cũng phải được hoàn tác.
- [ ] Offline dynamic connectivity bằng khoảng sống của cạnh và segment tree theo thời gian.
- [ ] Partially persistent DSU: hỏi trạng thái tại thời điểm cũ bằng lịch sử parent/size.
- [ ] Fully persistent DSU — R: cây phiên bản và chi phí của lớp dữ liệu persistent phía dưới.

<!-- study:08.2:start -->
<a id="practice-08-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-persistent_unionfind — Persistent Unionfind](https://judge.yosupo.jp/problem/persistent_unionfind) | Trực tiếp | Giữ lịch sử DSU; có thể xử lý version tree bằng rollback. | — | Chưa làm |  |
| 2 | [LC-dynamic_graph_vertex_add_component_sum — Dynamic Graph Vertex Add Component Sum](https://judge.yosupo.jp/problem/dynamic_graph_vertex_add_component_sum) | Trực tiếp | Khoảng sống cạnh + segment tree thời gian + rollback DSU. | — | Chưa làm |  |
| 3 | [CF-813F — Bipartite Checking](https://codeforces.com/problemset/problem/813/F) | Trực tiếp | Rollback parity DSU để duy trì tính hai phía theo thời gian. | 2500 | Chưa làm |  |

<!-- note:08.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:08.2:end -->
<!-- study:08.2:end -->

### 08.3. Reconstruction tree và các cách dùng ngưỡng — C/S

- [ ] Kruskal reconstruction tree: tạo node cho lần hợp nhất hai component khác nhau.
- [ ] Trọng số tại LCA mã hóa ngưỡng liên thông theo thứ tự cạnh đang xét.
- [ ] Truy vấn tập đỉnh đạt được bằng cách nâng tổ tiên tới giới hạn ngưỡng.
- [ ] Ghép Euler order của reconstruction tree với persistent/range query structures.
- [ ] Dựng theo thời gian đảo để đổi xóa thành thêm; cần biết toàn bộ thao tác trước.
- [ ] Phân biệt **DSU-tree/reachability tree** với **DSU on tree/sack** và với **centroid decomposition**.

<!-- study:08.3:start -->
<a id="practice-08-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1676 — Road Construction](https://cses.fi/problemset/task/1676) | Bước đệm | Đệm: theo dõi component khi thêm cạnh, trước khi lưu cây hợp nhất. | — | Chưa làm |  |
| 2 | [CF-1416D — Graph and Queries](https://codeforces.com/problemset/problem/1416/D) | Trực tiếp | Xử lý ngược, reconstruction tree, Euler order và segment tree. | 2600 | Chưa làm |  |
| 3 | [CF-1706E — Qpwoeirut and Vertices](https://codeforces.com/problemset/problem/1706/E) | Trực tiếp | Ngưỡng liên thông của tập đỉnh; reconstruction tree và LCA. | 2300 | Chưa làm |  |

<!-- note:08.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:08.3:end -->
<!-- study:08.3:end -->

**Tài liệu:** [CF — Reachability Tree / DSU-tree](https://codeforces.com/blog/entry/85714) ở X1 `document!11`; [CP-Algorithms — DSU](https://cp-algorithms.com/data_structures/disjoint_set_union.html) có trong X2 `No Type!78`.

<a id="k09"></a>

## 09. Offline, chia căn, Mo và chia để trị trên truy vấn

**Tiên quyết:** 03, 05, 08; LCA/Euler ở 14 cho truy vấn trên cây. **Đích hiểu:** khai thác việc biết trước dữ liệu, thứ tự truy vấn và cấu trúc thời gian.

### 09.1. Offline và divide-and-conquer — C/S

- [ ] Sort query theo một tham số; duy trì tập phần tử đã được kích hoạt bằng Fenwick/DSU.
- [ ] Reverse processing để chuyển deletion thành insertion; kiểm tra những thao tác không đảo được.
- [ ] CDQ divide-and-conquer: chia một chiều, xử lý tương tác trái→phải ở bước merge.
- [ ] Dominance 3D, điều kiện bằng nhau và tránh đếm trùng khi nhiều điểm có cùng tọa độ.
- [ ] Divide-and-conquer trên thời gian; thêm/xóa tác động bằng rollback hoặc hoàn tác có cấu trúc.
- [ ] Parallel binary search: nhiều truy vấn cùng tìm thời điểm đầu tiên đạt predicate đơn điệu.
- [ ] Overall binary search theo miền đáp án: phân hoạch query, cập nhật đếm và hoàn tác tác động.
- [ ] Persistent versions và offline sweep: chọn lưu lịch sử hay sắp lại thứ tự để tái sử dụng trạng thái.

<!-- study:09.1:start -->
<a id="practice-09-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-rectangle_sum — Rectangle Sum](https://judge.yosupo.jp/problem/rectangle_sum) | Trực tiếp | Offline sweep theo một chiều, Fenwick ở chiều còn lại. | — | Chưa làm |  |
| 2 | [CF-1093E — Intersection of Permutations](https://codeforces.com/problemset/problem/1093/E) | Một nhánh | Nhánh truy vấn giao hai hoán vị: mô hình 2D, CDQ/offline hoặc CTDL lồng. | 2400 | Chưa làm |  |
| 3 | [CF-1706E — Qpwoeirut and Vertices](https://codeforces.com/problemset/problem/1706/E) | Một nhánh | Parallel binary search theo thời điểm; đối chiếu reconstruction tree. | 2300 | Chưa làm |  |

<!-- note:09.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:09.1:end -->
<!-- study:09.1:end -->

### 09.2. Chia căn và phân loại nặng/nhẹ — C/S

- [ ] Block decomposition: phần nguyên block xử lý bằng summary, hai biên xử lý trực tiếp.
- [ ] Lazy theo block và tái dựng block; tối ưu block size từ biểu thức chi phí thực tế.
- [ ] Chia căn theo thời gian: gom update gần đây rồi rebuild phần nền.
- [ ] Heavy/light theo degree, tần suất hoặc số lần xuất hiện; chứng minh số phần tử nặng nhỏ.
- [ ] Batch rebuild, buffered updates và phân tích cân bằng giữa rebuild với query.
- [ ] Jump decomposition/sqrt decomposition trên cây; so sánh với binary lifting và HLD.
- [ ] Sqrt tree — R: phân lớp block và aggregate tiền tố/hậu tố; đánh giá lợi ích so với sparse table.

<!-- study:09.2:start -->
<a id="practice-09-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-13E — Holes](https://codeforces.com/problemset/problem/13/E) | Trực tiếp | Block decomposition cho jump query và rebuild một block. | 2700 | Chưa làm |  |
| 2 | [CF-1207F — Remainder Problem](https://codeforces.com/problemset/problem/1207/F) | Trực tiếp | Tách modulo nhỏ/lớn để cân bằng tiền xử lý và truy vấn. | 2100 | Chưa làm |  |
| 3 | [CF-710F — String Set Queries](https://codeforces.com/problemset/problem/710/F) | Một nhánh | Binary decomposition/rebuild các automaton khi tập mẫu thay đổi. | 2400 | Chưa làm |  |

<!-- note:09.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:09.2:end -->
<!-- study:09.2:end -->

### 09.3. Mo và những biến thể — C/S

- [ ] Mo trên mảng: duy trì add/remove ở hai đầu và cận di chuyển con trỏ.
- [ ] Sắp xếp R đảo chiều theo parity block; Hilbert order như một lựa chọn tối ưu locality.
- [ ] Mo có update: ba tọa độ L/R/time; apply/undo update phải biết giá trị cũ.
- [ ] Block size cỡ N^(2/3) trong mô hình ba chiều cân bằng; không áp công thức này cho mọi N,Q,U.
- [ ] Mo trên subtree dùng Euler entry order; trên path cần Euler hai lần, toggle và xử lý LCA.
- [ ] Rollback Mo/add-only Mo khi xóa khó; tách phần nền và phần tạm thời.
- [ ] Giảm chi phí mỗi bước bằng frequency-of-frequency, bucket và bộ đếm số giá trị hoạt động.
- [ ] Mo phù hợp query độc lập offline; phụ thuộc đáp án trước thường ngăn sắp lại tùy ý.

<!-- study:09.3:start -->
<a id="practice-09-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1734 — Distinct Values Queries](https://cses.fi/problemset/task/1734) | Trực tiếp | Mo đếm số giá trị khác nhau; so sánh với offline BIT. | — | Chưa làm |  |
| 2 | [CF-86D — Powerful array](https://codeforces.com/problemset/problem/86/D) | Trực tiếp | Thiết kế add/remove từ thay đổi tần suất. | 2200 | Chưa làm |  |
| 3 | [CF-940F — Machine Learning](https://codeforces.com/problemset/problem/940/F) | Trực tiếp | Mo ba chiều L/R/time và frequency-of-frequency. | 2600 | Chưa làm |  |

<!-- note:09.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:09.3:end -->
<!-- study:09.3:end -->

**Tài liệu:** [CF — Parallel Binary Search](https://codeforces.com/blog/entry/45578), [CF — Mo on Trees](https://codeforces.com/blog/entry/43230), [CF — Mo and 3D Mo](https://codeforces.com/blog/entry/83630), [VNOI — Chia căn](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/sqrt-decomposition.md).

<a id="k10"></a>

## 10. Quy hoạch động: mô hình trạng thái và các họ bài toán

**Tiên quyết:** 01, 03; thêm DAG/cây ở 12–14 khi cần. **Đích hiểu:** trạng thái giữ đủ thông tin cho tương lai và thứ tự chuyển không dùng dữ liệu chưa hợp lệ.

### 10.1. Nguyên lý thiết kế — N/C

- [ ] Optimal substructure, no-aftereffect và phân biệt trạng thái với lịch sử đầy đủ.
- [ ] Top-down memoization, bottom-up và DAG ngầm của quan hệ phụ thuộc.
- [ ] Base case, trạng thái bất khả thi, giá trị rỗng và trường hợp nghiệm không tồn tại.
- [ ] Đếm cách hay tối ưu; có thứ tự hay không thứ tự; cho phép dùng lại hay chỉ dùng một lần.
- [ ] Truy vết bằng parent hoặc tính lại; rolling array chỉ khi không phá phụ thuộc.
- [ ] Đổi chiều trạng thái: DP theo cost/value thay vì số lượng hoặc vị trí.
- [ ] Đổi nhãn trạng thái: chọn đại lượng nhỏ hơn làm chiều DP, rồi định nghĩa lại ý nghĩa mỗi ô thay vì chỉ hoán vị vòng lặp.
- [ ] Dominance pruning, Pareto frontier và loại những chiều suy được từ chiều khác.
- [ ] Counting DP và kiểm soát overcount bằng thứ tự chuẩn/chọn đại diện duy nhất.

<!-- study:10.1:start -->
<a id="practice-10-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1633 — Dice Combinations](https://cses.fi/problemset/task/1633) | Trực tiếp | Định nghĩa trạng thái đếm và điều kiện ban đầu. | — | Chưa làm |  |
| 2 | [CSES-1158 — Book Shop](https://cses.fi/problemset/task/1158) | Trực tiếp | Balo 0/1: giải thích thứ tự duyệt sức chứa. | — | Chưa làm |  |
| 3 | [CSES-1639 — Edit Distance](https://cses.fi/problemset/task/1639) | Trực tiếp | DP hai chiều, chuyển trạng thái và tối ưu bộ nhớ. | — | Chưa làm |  |

<!-- note:10.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:10.1:end -->
<!-- study:10.1:end -->

### 10.2. Các cấu trúc trạng thái phổ biến — N/C

- [ ] Knapsack 0/1, unbounded, bounded, group và multiple-choice; thứ tự vòng lặp là một phần của lời giải.
- [ ] Bounded knapsack bằng binary splitting hoặc deque theo lớp dư.
- [ ] Sequence DP: LIS, LCS, edit distance; tối ưu LIS không thay trực tiếp mọi DP dãy.
- [ ] Interval DP, split DP và thứ tự tăng độ dài đoạn.
- [ ] Partition DP, segmentation và đếm số nhóm.
- [ ] DP trên DAG, grid, tree và forest; tách chuyển con độc lập với chuyển có tương tác.
- [ ] Tree knapsack và chi phí gộp theo subtree size; không mặc định mọi phép gộp đều O(N²).
- [ ] Rerooting DP có phép kết hợp và chuyển qua cạnh; xử lý mọi con trừ một bằng prefix/suffix.
- [ ] DP theo thứ tự từ điển, ranking/unranking và đếm số cách hoàn tất một tiền tố.
- [ ] Open/close trick: xử lý đối tượng theo thứ tự, lưu số cấu trúc đang mở và quy tắc mở/đóng để thay lịch sử ghép cặp chi tiết.

<!-- study:10.2:start -->
<a id="practice-10-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1145 — Increasing Subsequence](https://cses.fi/problemset/task/1145) | Một nhánh | Nhánh sequence DP: LIS tăng nghiêm ngặt. | — | Chưa làm |  |
| 2 | [CSES-1097 — Removal Game](https://cses.fi/problemset/task/1097) | Một nhánh | Nhánh interval DP/minimax, dùng chênh lệch điểm. | — | Chưa làm |  |
| 3 | [CSES-1133 — Tree Distances II](https://cses.fi/problemset/task/1133) | Một nhánh | Nhánh tree DP và đổi gốc. | — | Chưa làm |  |

<!-- note:10.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:10.2:end -->
<!-- study:10.2:end -->

### 10.3. Bitmask, profile và automaton — C/S

- [ ] Subset DP với `dp[mask]`, trạng thái có điểm kết thúc và tập đã dùng.
- [ ] Duyệt mọi cặp `(mask,submask)` có tổng 3^N; tránh ghi nhầm thành N·2^N.
- [ ] Hamiltonian-path/TSP DP, assignment DP và subset partition DP như các mô hình trạng thái.
- [ ] SOS/zeta transform trên lattice tập con; tổng qua submask/supermask.
- [ ] Broken-profile DP theo bề rộng; số trạng thái phụ thuộc chiều nhỏ của bảng.
- [ ] Connectivity/plug DP: trạng thái nối các vị trí biên; chuẩn hóa nhãn component.
- [ ] Bracket encoding/Catalan states khi các kết nối không giao nhau trong mặt phẳng.
- [ ] Digit DP: tight, started, leading zero và thuộc tính từ chữ số đã đọc.
- [ ] DP với KMP/Aho automaton, số đường đi trong product graph và chuyển bằng ma trận.
- [ ] Meet-in-the-middle DP và ghép nửa trạng thái khi 2^N không đủ nhỏ.

<!-- study:10.3:start -->
<a id="practice-10-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1653 — Elevator Rides](https://cses.fi/problemset/task/1653) | Một nhánh | Subset DP với một trạng thái Pareto gọn cho mỗi mask. | — | Chưa làm |  |
| 2 | [CSES-2181 — Counting Tilings](https://cses.fi/problemset/task/2181) | Một nhánh | Broken-profile DP theo chiều nhỏ của bảng. | — | Chưa làm |  |
| 3 | [CSES-2220 — Counting Numbers](https://cses.fi/problemset/task/2220) | Một nhánh | Digit DP, leading zero, tight và chữ số trước. | — | Chưa làm |  |

<!-- note:10.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:10.3:end -->
<!-- study:10.3:end -->

### 10.4. Nén thông tin và khôi phục nghiệm — C/S

- [ ] Bitset knapsack: diễn giải dịch bit thành thêm trọng lượng.
- [ ] Sparse-state DP và số trạng thái thực sự có thể đạt; hash map có thể đổi bottleneck sang bộ nhớ.
- [ ] Hirschberg cho khôi phục LCS/DP thích hợp bằng bộ nhớ tuyến tính.
- [ ] Meet-in-the-middle kết hợp Pareto frontier; giữ nguyên thông tin tần suất nếu đang đếm.
- [ ] Checkpoint/recompute để đổi thời gian lấy bộ nhớ khi cần truy vết.
- [ ] Min-plus/max-plus matrix DP và phép gộp đoạn bằng ma trận chuyển.

<!-- study:10.4:start -->
<a id="practice-10-4"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1745 — Money Sums](https://cses.fi/problemset/task/1745) | Trực tiếp | Nén trạng thái boolean bằng bitset. | — | Chưa làm |  |
| 2 | [CSES-1628 — Meet in the Middle](https://cses.fi/problemset/task/1628) | Trực tiếp | Meet-in-the-middle và tần suất tổng trùng. | — | Chưa làm |  |
| 3 | [CSES-1145 — Increasing Subsequence](https://cses.fi/problemset/task/1145) | Trực tiếp | Dominance: giữ đuôi nhỏ nhất theo độ dài, bổ sung truy vết. | — | Chưa làm |  |

<!-- note:10.4:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:10.4:end -->
<!-- study:10.4:end -->

**Tài liệu:** [CF — Non-trivial DP Tricks](https://codeforces.com/blog/entry/47764), [CF — Knapsack, Subset Sum and (max,+) Convolution](https://codeforces.com/blog/entry/98663), [VNOI — DP cơ bản](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/dp/basic-dynamic-programming-1.md).

<a id="k11"></a>

## 11. Tối ưu DP: từ đại số tới tính lồi và đơn điệu

**Tiên quyết:** 10, 05–06, phép biến đổi đại số; hình học tuyến tính ở 26 giúp hiểu CHT. **Đích hiểu:** mỗi phép tối ưu có một mệnh đề cấu trúc cần chứng minh trước.

### 11.1. Loại tính toán lặp — C

- [ ] Prefix/suffix aggregate để thay một tổng/min/max trên đoạn bằng truy vấn nhanh.
- [ ] Fenwick/segment tree lưu những trạng thái hợp lệ theo giá trị hoặc tọa độ.
- [ ] Monotonic deque cho chuyển trạng thái trên cửa sổ có độ rộng hạn chế.
- [ ] Priority queue và multiset khi tập ứng viên thay đổi theo thời gian sống.
- [ ] Sweep theo một thuộc tính để chuyển ràng buộc nhiều chiều thành query cấu trúc dữ liệu.
- [ ] Lagrangian relaxation: đổi ràng buộc số lượng thành hệ số phạt, rồi nghiên cứu nghiệm tối ưu theo phạt.

<!-- study:11.1:start -->
<a id="practice-11-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1145 — Increasing Subsequence](https://cses.fi/problemset/task/1145) | Trực tiếp | LIS với Fenwick max trên miền giá trị đã nén. | — | Chưa làm |  |
| 2 | [CF-372C — Watching Fireworks is Fun](https://codeforces.com/problemset/problem/372/C) | Trực tiếp | Monotonic deque để tối ưu chuyển trạng thái trong cửa sổ. | 2100 | Chưa làm |  |
| 3 | [CF-833B — The Bakery](https://codeforces.com/problemset/problem/833/B) | Trực tiếp | Partition DP kết hợp lazy segment tree. | 2200 | Chưa làm |  |

<!-- note:11.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:11.1:end -->
<!-- study:11.1:end -->

### 11.2. Monge, D&C, Knuth và SMAWK — S

- [ ] Monge array/bất đẳng thức tứ giác; chọn chiều bất đẳng thức phù hợp với min hay max.
- [ ] Tách chi phí độc lập từng chỉ số để nhận ra cấu trúc Monge.
- [ ] D&C optimization cho `dp[t][i]=min_j(dp[t-1][j]+C(j,i))` khi opt theo i đơn điệu.
- [ ] Tính cost O(1), prefix cost hoặc giữ cửa sổ add/remove; chi phí cost phải được tính vào tổng độ phức tạp.
- [ ] Knuth cho interval DP: điều kiện chi phí phù hợp và `opt[l][r-1] ≤ opt[l][r] ≤ opt[l+1][r]`.
- [ ] Totally monotone matrix: ý nghĩa của tính đơn điệu trên mọi submatrix.
- [ ] SMAWK tìm row/column minima trong ma trận totally monotone ngầm; chi phí mỗi lần truy cập phải kiểm soát được.
- [ ] Online Monge/LARSCH — R: xử lý phụ thuộc cùng lớp khiến D&C từng lớp không dùng trực tiếp.
- [ ] Không dùng vài kết quả thực nghiệm về opt làm bằng chứng cho tính đơn điệu tổng quát.

<!-- study:11.2:start -->
<a id="practice-11-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-2086 — Subarray Squares](https://cses.fi/problemset/task/2086) | Trực tiếp | D&C DP khi vị trí chia tối ưu đơn điệu. | — | Chưa làm |  |
| 2 | [CF-321E — Ciel and Gondolas](https://codeforces.com/problemset/problem/321/E) | Trực tiếp | Chứng minh điều kiện cost và tính cost nhanh trước D&C. | 2600 | Chưa làm |  |
| 3 | [CSES-2088 — Knuth Division](https://cses.fi/problemset/task/2088) | Trực tiếp | Knuth cho interval DP; chưa yêu cầu cài SMAWK. | — | Chưa làm |  |

<!-- note:11.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:11.2:end -->
<!-- study:11.2:end -->

### 11.3. Convex Hull Trick và Li Chao — C/S

- [ ] Tách biểu thức DP thành `m_j*x_i+b_j` và phần chỉ phụ thuộc i.
- [ ] CHT deque với slope có thứ tự; query x đơn điệu và không đơn điệu là hai mô hình khác nhau.
- [ ] CHT binary search trên các giao điểm khi query x không đơn điệu nhưng hull được xây đúng.
- [ ] Dynamic line container và xử lý slope trùng.
- [ ] Li Chao tree: mỗi node giữ đường tốt ở midpoint, đi xuống phía còn có thể thắng.
- [ ] Coordinate-compressed Li Chao khi biết các x query; continuous/discrete domain và sai số so sánh.
- [ ] Chèn đường trên một đoạn, persistent Li Chao và rollback Li Chao.
- [ ] Chống tràn khi so sánh giao điểm; dùng phân số/nhân chéo thay số thực khi phù hợp.

<!-- study:11.3:start -->
<a id="practice-11-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-line_add_get_min — Line Add Get Min](https://judge.yosupo.jp/problem/line_add_get_min) | Trực tiếp | Chèn đường thẳng và query min bằng Li Chao/line container. | — | Chưa làm |  |
| 2 | [LC-segment_add_get_min — Segment Add Get Min](https://judge.yosupo.jp/problem/segment_add_get_min) | Trực tiếp | Chỉ cho phép đường thắng trên đoạn miền x. | — | Chưa làm |  |
| 3 | [CSES-2085 — Monster Game II](https://cses.fi/problemset/task/2085) | Trực tiếp | Đổi DP thành truy vấn đường; xử lý x không đơn điệu. | — | Chưa làm |  |

<!-- note:11.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:11.3:end -->
<!-- study:11.3:end -->

### 11.4. Slope Trick, WQS và tropical viewpoint — S/R

- [ ] Biểu diễn hàm lồi tuyến tính từng đoạn bằng breakpoint và độ đổi slope.
- [ ] Cộng `|x-a|`, lấy prefix/suffix minimum, dịch hàm và gộp những biểu diễn thích hợp.
- [ ] Slope Trick bằng hai heap; lazy offset và ý nghĩa của tập điểm đạt cực tiểu.
- [ ] Phân biệt giữ toàn bộ hàm chi phí với chỉ giữ giá trị tối ưu tại một x.
- [ ] WQS/Aliens trick: tối ưu giá trị cộng phạt λ·số nhóm, lấy đồng thời cost và count.
- [ ] Monotonicity của count theo λ; quy tắc phá hòa và khôi phục nghiệm đúng số nhóm.
- [ ] Lồi/lõm rời rạc của hàm giá trị; Lagrangian có thể chỉ cho bao lồi nếu thiếu cấu trúc bảo đảm.
- [ ] Min-plus/max-plus convolution; không áp NTT thường cho phép cộng/nhân tropical.
- [ ] Tối ưu convolution khi một dãy lồi/lõm hoặc có cấu trúc Monge; cần nêu rõ lớp đầu vào.

<!-- study:11.4:start -->
<a id="practice-11-4"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-713C — Sonya and Problem Wihtout a Legend](https://codeforces.com/problemset/problem/713/C) | Một nhánh | Nhánh Slope Trick: điều chỉnh dãy tăng qua hàm chi phí lồi. | 2300 | Chưa làm |  |
| 2 | [LC-min_plus_convolution_convex_arbitrary — Min Plus Convolution (Convex and Arbitrary)](https://judge.yosupo.jp/problem/min_plus_convolution_convex_arbitrary) | Một nhánh | Nhánh tropical convolution với một dãy lồi. | — | Chưa làm |  |
| 3 | [OJUZ-IOI16-aliens — Aliens](https://oj.uz/problem/view/IOI16_aliens) | Một nhánh | Nhánh WQS/Aliens: phạt số nhóm, phá hòa và khôi phục cardinality. | — | Chưa làm |  |

<!-- note:11.4:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:11.4:end -->
<!-- study:11.4:end -->

**Tài liệu:** [CF — Quadrangle Inequality](https://codeforces.com/blog/entry/86306), [CP-Algorithms — D&C DP](https://cp-algorithms.com/dynamic_programming/divide-and-conquer-dp.html), [Knuth](https://cp-algorithms.com/dynamic_programming/knuth-optimization.html), [CHT/Li Chao](https://cp-algorithms.com/geometry/convex_hull_trick.html), [CF — Slope Trick](https://codeforces.com/blog/entry/47821), [USACO Guide — Slope Trick](https://usaco.guide/adv/slope-trick?lang=cpp). X1 còn lưu [bài tối ưu DP từ N³ xuống N log²N](https://codeforces.com/blog/entry/49691); nên đọc sau khi có các khái niệm ở đây.

<a id="k12"></a>

## 12. Đồ thị: duyệt, liên thông và phân rã cấu trúc

**Tiên quyết:** 01–03. **Đích hiểu:** chọn biểu diễn đúng và đưa đồ thị về DAG/cây/khối đơn giản hơn.

### 12.1. Ngôn ngữ đồ thị và phép duyệt — N

- [ ] Vô hướng/có hướng, đa cạnh, self-loop, bậc, walk/trail/path/cycle.
- [ ] Connected component, weak/strong connectivity và reachable set.
- [ ] DFS tree, BFS tree; tree/back/forward/cross edge theo loại đồ thị.
- [ ] Thời gian vào/ra DFS và quan hệ tổ tiên; phân biệt cạnh cha với đỉnh cha trong đa đồ thị.
- [ ] Multi-source BFS, BFS trên trạng thái và product graph với parity/automaton.
- [ ] Topological sorting bằng Kahn hoặc DFS; cách phát hiện không phải DAG.
- [ ] Functional graph: chu trình, cây đổ vào chu trình, indegree peeling và binary lifting.
- [ ] Floyd cycle finding trên hàm lặp; phân biệt với Floyd–Warshall đường đi ngắn nhất.

<!-- study:12.1:start -->
<a id="practice-12-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1192 — Counting Rooms](https://cses.fi/problemset/task/1192) | Trực tiếp | DFS/BFS trên grid và đủ mọi component. | — | Chưa làm |  |
| 2 | [CSES-1667 — Message Route](https://cses.fi/problemset/task/1667) | Trực tiếp | BFS truy vết đường đi ít cạnh nhất. | — | Chưa làm |  |
| 3 | [CSES-1679 — Course Schedule](https://cses.fi/problemset/task/1679) | Trực tiếp | Topo và phát hiện chu trình trong đồ thị phụ thuộc. | — | Chưa làm |  |

<!-- note:12.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:12.1:end -->
<!-- study:12.1:end -->

### 12.2. Cầu, khớp, SCC và cây khối — C

- [ ] Low-link trên đồ thị vô hướng; điều kiện cầu và điều kiện đỉnh khớp.
- [ ] Edge-biconnected component và bridge tree.
- [ ] Vertex-biconnected component, edge stack và block-cut forest.
- [ ] Tarjan/Kosaraju SCC; low-link của SCC không có cùng quy tắc với cầu/khớp.
- [ ] Condensation DAG và tổng hợp thông tin component trước khi DP.
- [ ] Strong orientation và quan hệ giữa cầu với khả năng định hướng liên thông mạnh.
- [ ] Cactus graph: mỗi cạnh thuộc tối đa một chu trình đơn; xử lý block là cạnh/chu trình.
- [ ] DFS-tree arguments để phân loại những cạnh/đỉnh có ảnh hưởng đặc biệt.

<!-- study:12.2:start -->
<a id="practice-12-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-two_edge_connected_components — Two-Edge-Connected Components](https://judge.yosupo.jp/problem/two_edge_connected_components) | Trực tiếp | Low-link tìm cầu rồi co 2-edge-connected components. | — | Chưa làm |  |
| 2 | [LC-biconnected_components — Biconnected Components](https://judge.yosupo.jp/problem/biconnected_components) | Trực tiếp | Edge stack, đỉnh khớp và khối song liên thông đỉnh. | — | Chưa làm |  |
| 3 | [LC-scc — Strongly Connected Components](https://judge.yosupo.jp/problem/scc) | Trực tiếp | Tarjan/Kosaraju và thứ tự component của condensation DAG. | — | Chưa làm |  |

<!-- note:12.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:12.2:end -->
<!-- study:12.2:end -->

### 12.3. Euler, thứ tự và hệ ràng buộc — C/S

- [ ] Điều kiện đường đi/chu trình Euler cho đồ thị có hướng và vô hướng.
- [ ] Hierholzer, edge ID và kiểm tra mọi cạnh thuộc cùng phần có thể đi được.
- [ ] De Bruijn sequence như Euler trên đồ thị trạng thái chuỗi.
- [ ] Difference constraints `x_v-x_u≤w`; chuyển sang cạnh và phát hiện chu trình âm.
- [ ] 2-SAT: implication graph, SCC và dựng phép gán theo thứ tự component.
- [ ] At-most-one constraints bằng auxiliary variables; kiểm soát số cạnh sinh ra.
- [ ] Không coi SAT ba literal tùy ý là mở rộng tuyến tính của 2-SAT.

<!-- study:12.3:start -->
<a id="practice-12-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1691 — Mail Delivery](https://cses.fi/problemset/task/1691) | Một nhánh | Euler trail vô hướng bằng Hierholzer và edge ID. | — | Chưa làm |  |
| 2 | [LC-two_sat — 2 Sat](https://judge.yosupo.jp/problem/two_sat) | Một nhánh | Implication graph và dựng phép gán từ SCC. | — | Chưa làm |  |
| 3 | [CF-1850H — The Third Letter](https://codeforces.com/problemset/problem/1850/H) | Một nhánh | Hệ ràng buộc hiệu bằng nhau, phát hiện mâu thuẫn bằng potential. | 1700 | Chưa làm |  |

<!-- note:12.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:12.3:end -->
<!-- study:12.3:end -->

**Tài liệu:** VNOI trong X2 `Danh sách Thuật toán` có các hàng DFS/BFS, khớp/cầu, SCC, topo và 2-SAT; xem [VNOI Wiki](https://wiki.vnoi.info/). Tham khảo bổ sung [CP-Algorithms — SCC](https://cp-algorithms.com/graph/strongly-connected-components.html), [2-SAT](https://cp-algorithms.com/graph/2SAT.html).

<a id="k13"></a>

## 13. Đường đi ngắn nhất, đường đi đặc biệt và cây khung

**Tiên quyết:** 08, 12, heap và số học an toàn. **Đích hiểu:** điều kiện trọng số quyết định thuật toán và mô hình hóa đôi khi quan trọng hơn tối ưu heap.

### 13.1. Đường đi theo loại trọng số — N/C

- [ ] BFS cho trọng số bằng nhau, 0–1 BFS cho cạnh 0/1 và deque invariant.
- [ ] Dijkstra với trọng số không âm; stale heap entry và cận trên đồ thị thưa/dày.
- [ ] Dial/bucket và radix heap cho khoảng cách nguyên trong những miền phù hợp.
- [ ] Bellman–Ford: chu trình âm, propagation từ các đỉnh bị ảnh hưởng và đường đi bất khả thi.
- [ ] SPFA không có bảo đảm nhanh trên đồ thị tùy ý; xét cận worst-case trước khi chọn.
- [ ] Floyd–Warshall, thứ tự vòng lặp theo đỉnh trung gian và cập nhật theo thứ tự thêm đỉnh.
- [ ] Johnson reweighting; potential biến trọng số cạnh thành không âm khi không có chu trình âm.
- [ ] DAG shortest/longest path bằng topo, kể cả khi trọng số âm.

<!-- study:13.1:start -->
<a id="practice-13-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-shortest_path — Shortest Path](https://judge.yosupo.jp/problem/shortest_path) | Trực tiếp | Dijkstra với heap và truy vết cạnh. | — | Chưa làm |  |
| 2 | [CF-20C — Dijkstra?](https://codeforces.com/problemset/problem/20/C) | Trực tiếp | Dijkstra trên đồ thị thưa; stale entries và overflow. | 1900 | Chưa làm |  |
| 3 | [CSES-1195 — Flight Discount](https://cses.fi/problemset/task/1195) | Trực tiếp | Layered graph hoặc hai lượt Dijkstra với quyền giảm giá. | — | Chưa làm |  |

<!-- note:13.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:13.1:end -->
<!-- study:13.1:end -->

### 13.2. Mô hình hóa và những biến thể — C/S/R

- [ ] Layered graph cho số lần dùng quyền đặc biệt, parity, resource budget hoặc chế độ di chuyển.
- [ ] Super-source/sink, multi-source và đường đi trên đồ thị đảo.
- [ ] Segment tree graph cho cạnh tới một khoảng; implicit graph và sinh cạnh khi cần.
- [ ] Tight-edge subgraph; đếm đường ngắn nhất cần cẩn thận nếu có chu trình tổng 0.
- [ ] Shortest-path DAG khi trọng số dương; không suy DAG này khi có cạnh 0.
- [ ] K shortest walks khác K shortest simple paths; Yen/Eppstein là những nhánh chuyên sâu khác nhau.
- [ ] Replacement paths và sensitivity khi xóa một cạnh/đỉnh — S/R.
- [ ] Minimax/bottleneck path, widest path và thay phép cộng bằng max/min phù hợp.
- [ ] Minimum mean cycle — R: giá trị trung bình cạnh, khác minimum total-weight cycle.

<!-- study:13.2:start -->
<a id="practice-13-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1673 — High Score](https://cses.fi/problemset/task/1673) | Một nhánh | Đường đi lớn nhất và chu trình có thể ảnh hưởng đích. | — | Chưa làm |  |
| 2 | [CF-786B — Legacy](https://codeforces.com/problemset/problem/786/B) | Một nhánh | Segment tree graph cho cạnh điểm-đoạn/đoạn-điểm. | 2300 | Chưa làm |  |
| 3 | [LC-k_shortest_walk — K-Shortest Walk](https://judge.yosupo.jp/problem/k_shortest_walk) | Một nhánh | K đường đi dạng walk; phân biệt với simple paths. | — | Chưa làm |  |

<!-- note:13.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:13.2:end -->
<!-- study:13.2:end -->

### 13.3. Cây khung và cấu trúc theo ngưỡng — C/S

- [ ] Cut property, cycle property và chứng minh Kruskal/Prim.
- [ ] Borůvka: cạnh ra nhẹ nhất của mỗi component, số component giảm theo pha.
- [ ] MST uniqueness, cạnh bắt buộc/có thể xuất hiện/không xuất hiện; xử lý nhóm cạnh bằng trọng số.
- [ ] Second-best MST và maximum edge trên đường đi trong MST.
- [ ] Minimax connectivity qua MST/reconstruction tree; chọn chiều sort đúng với bài maximin.
- [ ] Offline MST với cập nhật hoặc divide-and-conquer — R: lọc cạnh bằng contraction/deletion có chứng minh.
- [ ] Directed minimum spanning arborescence/Chu–Liu–Edmonds — S/R: không phải chạy Kruskal trên cạnh có hướng.
- [ ] Đếm cây khung bằng Matrix–Tree theorem sau khi đã học determinant ở 20.

<!-- study:13.3:start -->
<a id="practice-13-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-minimum_spanning_tree — Minimum Spanning Tree](https://judge.yosupo.jp/problem/minimum_spanning_tree) | Trực tiếp | Kruskal/Prim và chứng minh cut property. | — | Chưa làm |  |
| 2 | [CF-609E — Minimum spanning tree for each edge](https://codeforces.com/problemset/problem/609/E) | Trực tiếp | MST bắt buộc chứa một cạnh bằng maximum trên đường cây. | 2100 | Chưa làm |  |
| 3 | [LC-directedmst — Directed MST](https://judge.yosupo.jp/problem/directedmst) | Một nhánh | Minimum arborescence: Chu-Liu/Edmonds, không dùng Kruskal thường. | — | Chưa làm |  |

<!-- note:13.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:13.3:end -->
<!-- study:13.3:end -->

**Tài liệu:** [CP-Algorithms — Dijkstra](https://cp-algorithms.com/graph/dijkstra.html), [Kruskal](https://cp-algorithms.com/graph/mst_kruskal.html), [Kirchhoff](https://cp-algorithms.com/graph/kirchhoff-theorem.html), [CF — Reachability Tree](https://codeforces.com/blog/entry/85714).

<a id="k14"></a>

## 14. Cây tĩnh: tổ tiên, phân rã và tổng hợp trên đường đi

**Tiên quyết:** 05–06, 10, 12–13. **Đích hiểu:** chọn phép biến đổi đúng cho subtree, path, tập đỉnh đánh dấu hoặc mọi gốc.

### 14.1. Những biểu diễn cơ bản — N/C

- [ ] Rooted/unrooted tree, parent/depth, subtree size, diameter, center và centroid.
- [ ] Center tối ưu eccentricity, centroid cân bằng kích thước; hai khái niệm không đồng nhất.
- [ ] Euler entry order cho subtree; Euler walk cho LCA; Euler hai lần để toggle trong Mo.
- [ ] Binary lifting, kth ancestor, LCA và kth vertex trên đường đi.
- [ ] LCA bằng Euler+RMQ, Tarjan offline LCA và RMQ ±1 chuyên sâu.
- [ ] Tree difference trên node/cạnh; công thức theo LCA và một lượt cộng dồn hậu thứ tự.
- [ ] Truy vấn với gốc thay đổi: phân loại quan hệ tổ tiên thay vì xây lại toàn cây.

<!-- study:14.1:start -->
<a id="practice-14-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-lca — Lowest Common Ancestor](https://judge.yosupo.jp/problem/lca) | Trực tiếp | Binary lifting hoặc Euler+RMQ cho LCA. | — | Chưa làm |  |
| 2 | [LC-jump_on_tree — Jump on Tree](https://judge.yosupo.jp/problem/jump_on_tree) | Trực tiếp | Kth node trên đường đi bằng LCA và ancestor jumps. | — | Chưa làm |  |
| 3 | [CSES-1136 — Counting Paths](https://cses.fi/problemset/task/1136) | Trực tiếp | Tree difference trên node rồi cộng dồn hậu thứ tự. | — | Chưa làm |  |

<!-- note:14.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:14.1:end -->
<!-- study:14.1:end -->

### 14.2. DP, gộp nhỏ vào lớn và phân rã — C/S

- [ ] Subtree DP, rerooting DP và tổng hợp mọi hướng qua một node.
- [ ] Small-to-large bằng map/set; chi phí thao tác container có thể tạo thêm log.
- [ ] Sack/DSU on tree với heavy child, keep flag và mảng đếm toàn cục.
- [ ] HLD: path thành O(log N) đoạn; ghép aggregate đúng chiều từ u tới v.
- [ ] HLD kết hợp subtree range; tránh nhầm vị trí node với giá trị cạnh dẫn vào node.
- [ ] Centroid decomposition: mỗi thành phần sau cắt ≤N/2, độ sâu decomposition O(log N).
- [ ] Tổng hợp đường đi qua centroid theo từng nhánh để tránh ghép hai đầu cùng subtree.
- [ ] Centroid ancestor distances cho truy vấn nearest marked/farthest marked với cấu trúc phù hợp.
- [ ] Long-chain decomposition — S/R: chọn con theo chiều cao, khác heavy child theo subtree size.
- [ ] Tree contraction/rake-compress — R: co cây để tổng hợp hoặc xây dynamic tree DP.

<!-- study:14.2:start -->
<a id="practice-14-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1133 — Tree Distances II](https://cses.fi/problemset/task/1133) | Một nhánh | Rerooting tổng khoảng cách qua kích thước subtree. | — | Chưa làm |  |
| 2 | [CF-600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | Một nhánh | Sack/small-to-large cho thống kê màu trong subtree. | 2300 | Chưa làm |  |
| 3 | [CSES-2134 — Path Queries II](https://cses.fi/problemset/task/2134) | Một nhánh | HLD + segment tree cho maximum trên path. | — | Chưa làm |  |

<!-- note:14.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:14.2:end -->
<!-- study:14.2:end -->

### 14.3. Virtual tree, tree metrics và cấu trúc nhận dạng — C/S/R

- [ ] Virtual tree: sort tập node theo tin, thêm LCA cần thiết, dựng bằng stack.
- [ ] O(K) node sau khi thêm LCA cho tập K node; xử lý trùng và trọng số cạnh nén.
- [ ] Pairwise distances, Steiner subtree trong cây và đóng góp cạnh theo số node đánh dấu hai phía.
- [ ] Centroid versus virtual tree: một cấu trúc cố định cho nhiều update khác cây phụ cho từng tập query.
- [ ] Tree hashing, rooted tree isomorphism/AHU và phân biệt hash xác suất với canonical form.
- [ ] Prüfer code, degree sequence của cây và đếm cây gắn nhãn.
- [ ] Tree automata và DP trên tree decomposition — R: cầu nối tới thuật toán theo treewidth ở 29.

<!-- study:14.3:start -->
<a id="practice-14-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-rooted_tree_isomorphism_classification — Rooted Tree Isomorphism Classification](https://judge.yosupo.jp/problem/rooted_tree_isomorphism_classification) | Một nhánh | Canonical form/isomorphism của rooted trees. | — | Chưa làm |  |
| 2 | [CF-613D — Kingdom and its Cities](https://codeforces.com/problemset/problem/613/D) | Một nhánh | Virtual tree từ tập đỉnh đánh dấu và DP trên cây nén. | 2800 | Chưa làm |  |
| 3 | [LC-frequency_table_of_tree_distance — Frequency Table of Tree Distance](https://judge.yosupo.jp/problem/frequency_table_of_tree_distance) | Một nhánh | Phân bố khoảng cách; centroid kết hợp convolution. | — | Chưa làm |  |

<!-- note:14.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:14.3:end -->
<!-- study:14.3:end -->

**Tài liệu từ Excel:** [VNOI — LCA](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/lca-binlift.md), [Euler Tour](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/graph-theory/euler-tour-on-tree.md), [HLD](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/heavy-light-decomposition.md), [Centroid](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/graph-theory/centroid-decomposition.md), [CF — Sack](https://codeforces.com/blog/entry/44351).

<a id="k15"></a>

## 15. Cây động và DP khi cấu trúc thay đổi

**Tiên quyết:** 07 về splay/treap; 14 về aggregate có hướng và phân rã cây. **Đích hiểu:** phân biệt thay giá trị trên cây cố định với thêm/xóa cạnh làm đổi topology.

### 15.1. Link-Cut Tree — S

- [ ] Preferred paths, auxiliary splay tree và represented forest.
- [ ] `access`, `makeroot`, `findroot`, `link`, `cut`; điều kiện thêm cạnh không tạo chu trình.
- [ ] Lazy reverse và push đầy đủ trước rotate/splay.
- [ ] Phân biệt parent trong represented tree với quan hệ parent trong auxiliary tree.
- [ ] Path aggregate cho sum/min/max, hash hoặc ma trận; lưu hai chiều nếu phép gộp không giao hoán.
- [ ] Subtree aggregate với virtual children; cập nhật đóng góp khi một cạnh đổi preferred/virtual.
- [ ] Cận khấu hao của chuỗi thao tác, không suy worst-case O(log N) cho từng splay.

<!-- study:15.1:start -->
<a id="practice-15-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-dynamic_tree_vertex_add_path_sum — Dynamic Tree Vertex Add Path Sum](https://judge.yosupo.jp/problem/dynamic_tree_vertex_add_path_sum) | Trực tiếp | LCT link/cut và path aggregate. | — | Chưa làm |  |
| 2 | [LC-dynamic_tree_vertex_set_path_composite — Dynamic Tree Vertex Set Path Composite](https://judge.yosupo.jp/problem/dynamic_tree_vertex_set_path_composite) | Trực tiếp | LCT với aggregate không giao hoán; giữ cả hai chiều. | — | Chưa làm |  |
| 3 | [LC-incremental_minimum_spanning_forest — Incremental Minimum Spanning Forest](https://judge.yosupo.jp/problem/incremental_minimum_spanning_forest) | Trực tiếp | LCT tìm cạnh lớn nhất trên chu trình khi thêm cạnh. | — | Chưa làm |  |

<!-- note:15.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:15.1:end -->
<!-- study:15.1:end -->

### 15.2. Euler Tour Tree, Top Tree và dynamic DP — S/R

- [ ] Euler Tour Tree dùng balanced BST biểu diễn tour; split/merge khi link/cut.
- [ ] Component/subtree aggregate của ETT khác với path query tự nhiên của LCT.
- [ ] Top Tree — R: gom cluster có ít boundary vertices, định nghĩa phép merge của cluster.
- [ ] Dynamic diameter và dynamic DP qua thông tin cluster.
- [ ] Dynamic tree DP trên topology cố định bằng HLD + ma trận chuyển.
- [ ] Dynamic DP khi link/cut cần cấu trúc mạnh hơn và phép kết hợp có thể tái tổng hợp.
- [ ] Fully dynamic connectivity trên đồ thị tổng quát không được giải chỉ bằng một LCT của spanning forest.

<!-- study:15.2:start -->
<a id="practice-15-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-dynamic_tree_vertex_add_subtree_sum — Dynamic Tree Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/dynamic_tree_vertex_add_subtree_sum) | Một nhánh | Nhánh ETT hoặc LCT có virtual-subtree aggregate. | — | Chưa làm |  |
| 2 | [LC-dynamic_tree_subtree_add_subtree_sum — Dynamic Tree Subtree Add Subtree Sum](https://judge.yosupo.jp/problem/dynamic_tree_subtree_add_subtree_sum) | Một nhánh | Subtree update/query khi topology thay đổi. | — | Chưa làm |  |
| 3 | [LC-point_set_tree_path_composite_sum — Point Set Tree Path Composite Sum](https://judge.yosupo.jp/problem/point_set_tree_path_composite_sum) | Một nhánh | Dynamic tree DP/aggregate trên cây cố định; Top Tree là lựa chọn mở rộng. | — | Chưa làm |  |

<!-- note:15.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:15.2:end -->
<!-- study:15.2:end -->

**Tài liệu:** [CF — Tổng mục Trees](https://codeforces.com/blog/entry/91363) để tìm tutorial do tác giả viết về Link-Cut Tree, Euler Tour Tree và subtree information. Đây là nhánh chuyên sâu, nên đọc sau khi tự giải thích được splay và aggregate hai chiều.

<a id="k16"></a>

## 16. Luồng, cặp ghép, lát cắt và đối ngẫu

**Tiên quyết:** 12–13, heap và tổ chức cạnh ngược. **Đích hiểu:** viết được mô hình mạng và chỉ ra đối tượng của đề toán tương ứng với flow/cut/matching nào.

### 16.1. Max flow và circulation — C/S

- [ ] Capacity, conservation, residual capacity và reverse edge; residual edge không chỉ là cạnh gốc ngược chiều.
- [ ] Augmenting path, Ford–Fulkerson và phụ thuộc vào tổng flow khi capacity nguyên.
- [ ] Edmonds–Karp, Dinic level graph/blocking flow và current-arc optimization.
- [ ] Push–relabel: height, excess và admissible edge — S.
- [ ] Max-flow min-cut; lấy phần reachable trong residual graph để khôi phục cut.
- [ ] Edge-disjoint/vertex-disjoint paths bằng capacity và tách đỉnh.
- [ ] Lower/upper bounds, demand balance, super-source/sink và feasible circulation.
- [ ] Minimum/maximum feasible s→t flow với cận dưới; xử lý cạnh phụ và flow ban đầu cẩn thận.

<!-- study:16.1:start -->
<a id="practice-16-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1694 — Download Speed](https://cses.fi/problemset/task/1694) | Trực tiếp | Dinic, mạng dư và cạnh ngược. | — | Chưa làm |  |
| 2 | [CSES-1695 — Police Chase](https://cses.fi/problemset/task/1695) | Trực tiếp | Max-flow min-cut và truy vết các cạnh bị cắt. | — | Chưa làm |  |
| 3 | [LC-min_cost_b_flow — Minimum Cost b-flow](https://judge.yosupo.jp/problem/min_cost_b_flow) | Một nhánh | Circulation có lower/upper bounds và balance; cần học thêm min-cost. | — | Chưa làm |  |

<!-- note:16.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:16.1:end -->
<!-- study:16.1:end -->

### 16.2. Min-cost flow và min-cut modeling — C/S

- [ ] Successive shortest augmenting path, reverse cost và potential/reduced cost.
- [ ] Khởi tạo potential hợp lệ khi có cạnh âm; không dùng Dijkstra thường trên residual cost âm.
- [ ] Negative cycles, giả thiết của thuật toán và sự khác nhau giữa min-cost fixed-flow với min-cost circulation.
- [ ] Cost-scaling/capacity-scaling — R: hướng tăng tốc cho lớp input phù hợp.
- [ ] Maximum-weight closure, project selection và cut biểu diễn lựa chọn kéo theo.
- [ ] Binary energy minimization khi pairwise term thỏa điều kiện submodular biểu diễn bằng cut.
- [ ] Gomory–Hu tree cho mọi pair min-cut trên đồ thị vô hướng.
- [ ] Global min-cut/Stoer–Wagner; khác với min-cut giữa hai đỉnh cố định.

<!-- study:16.2:start -->
<a id="practice-16-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-2130 — Distinct Routes II](https://cses.fi/problemset/task/2130) | Trực tiếp | Min-cost flow với chi phí trên đường và số lượng vận chuyển. | — | Chưa làm |  |
| 2 | [CF-1082G — Petya and Graph](https://codeforces.com/problemset/problem/1082/G) | Trực tiếp | Maximum-weight closure chuyển thành min-cut. | 2400 | Chưa làm |  |
| 3 | [LC-min_cost_b_flow — Minimum Cost b-flow](https://judge.yosupo.jp/problem/min_cost_b_flow) | Trực tiếp | Min-cost circulation có cận dưới và demand. | — | Chưa làm |  |

<!-- note:16.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:16.2:end -->
<!-- study:16.2:end -->

### 16.3. Matching và những định lý liên quan — C/S/R

- [ ] Kuhn augmenting path; chọn phía xuất phát để giảm hằng số.
- [ ] Hopcroft–Karp: phân lớp các augmenting path ngắn nhất và tăng nhiều đường trong một pha.
- [ ] Hall's theorem cho tồn tại perfect matching trên đồ thị hai phía.
- [ ] König: maximum matching bằng minimum vertex cover chỉ trong đồ thị hai phía.
- [ ] Maximum independent set trong bipartite graph qua phần bù minimum vertex cover.
- [ ] Minimum path cover trong DAG và reduction sang bipartite matching; kiểm tra giả thiết DAG.
- [ ] Hungarian/primal–dual cho assignment có trọng số; label, slack và complementary slackness.
- [ ] Blossom/Edmonds cho matching tổng quát — S/R: odd cycle contraction.
- [ ] Weighted blossom và Tutte matrix — R: phân biệt thuật toán tổ hợp với kiểm tra đại số ngẫu nhiên.
- [ ] Stable matching — S: stability khác tối ưu tổng trọng số; Gale–Shapley và phía chủ động đề xuất.

<!-- study:16.3:start -->
<a id="practice-16-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-bipartitematching — Matching on Bipartite Graph](https://judge.yosupo.jp/problem/bipartitematching) | Trực tiếp | Kuhn/Hopcroft-Karp và khôi phục matching. | — | Chưa làm |  |
| 2 | [LC-assignment — Assignment Problem](https://judge.yosupo.jp/problem/assignment) | Một nhánh | Nhánh Hungarian cho assignment có trọng số. | — | Chưa làm |  |
| 3 | [LC-general_matching — Matching on General Graph](https://judge.yosupo.jp/problem/general_matching) | Một nhánh | Nhánh blossom trên đồ thị không nhất thiết hai phía. | — | Chưa làm |  |

<!-- note:16.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:16.3:end -->
<!-- study:16.3:end -->

**Tài liệu:** [CF — Dinitz](https://codeforces.com/blog/entry/104960) ở X2 `Template  Contest!45`; [CP-Algorithms — Dinic](https://cp-algorithms.com/graph/dinic.html), [Flow with demands](https://cp-algorithms.com/graph/flow_with_demands.html), [Min-cost flow](https://cp-algorithms.com/graph/min_cost_flow.html), [Hungarian](https://cp-algorithms.com/graph/hungarian-algorithm.html).

<a id="k17"></a>

## 17. Đồ thị chuyên sâu và các lớp đồ thị đặc biệt

**Tiên quyết:** 12–16; 19–20 cho đếm và đại số. **Đích hiểu:** tận dụng cấu trúc đặc biệt thay vì coi mọi đồ thị là đồ thị tổng quát.

### 17.1. Đồ thị phẳng và liên thông — S/R

- [ ] Planar graph khác một bản vẽ cụ thể; embedding, cyclic order các cạnh và face.
- [ ] Euler formula với số component; phân biệt mặt ngoài và biên có lặp.
- [ ] Half-edge/DCEL để duyệt các face của embedding.
- [ ] Planar dual, bridge tương ứng self-loop của dual và quan hệ cycle–cut.
- [ ] Shortest path/min-cut qua dual cần kiểm tra đúng điều kiện embedding và vị trí nguồn/đích.
- [ ] Planar separator — R: chia đồ thị bằng tập đỉnh nhỏ, vai trò trong chia để trị.
- [ ] k-edge/k-vertex connectivity, Menger và tách đỉnh để mô hình hóa vertex cut.

<!-- study:17.1:start -->
<a id="practice-17-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1695 — Police Chase](https://cses.fi/problemset/task/1695) | Bước đệm | Đệm về cut và edge connectivity trước khi học planar dual. | — | Chưa làm |  |
| 2 | [LC-three_edge_connected_components — Three-Edge-Connected Components](https://judge.yosupo.jp/problem/three_edge_connected_components) | Một nhánh | Nhánh phân rã theo liên thông cạnh bậc cao. | — | Chưa làm |  |
| 3 | [LC-global_minimum_cut_of_dynamic_star_augmented_graph — Global Minimum Cut of Dynamic Star Augmented Graph](https://judge.yosupo.jp/problem/global_minimum_cut_of_dynamic_star_augmented_graph) | Một nhánh | Nhánh global cut; mô hình chuyên biệt, không mặc định đồ thị phẳng. | — | Chưa làm |  |

<!-- note:17.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:17.1:end -->
<!-- study:17.1:end -->

### 17.2. Cấu trúc đặc biệt — C/S/R

- [ ] Bipartite, complete multipartite, interval và comparability graphs: nhận biết cấu trúc được đảm bảo.
- [ ] Chordal graph, perfect elimination ordering và maximum cardinality search — S.
- [ ] Perfect graph — R: phân biệt định lý cấu trúc với thuật toán đơn giản cho lớp con cụ thể.
- [ ] Tournament: tính chất Hamiltonian path và cấu trúc SCC.
- [ ] Cactus, pseudoforest và functional graph: giới hạn số chu trình giúp thiết kế DP.
- [ ] Dominator tree trong flow graph — S/R: đỉnh bắt buộc đi qua trên mọi đường từ một nguồn.
- [ ] Transitive closure, transitive reduction của DAG và bitset reachability.
- [ ] Graph degeneracy, k-core peeling và hướng cạnh theo thứ tự bậc nhỏ.
- [ ] Tam giác/4-cycle counting theo heavy-light degree hoặc degeneracy orientation.
- [ ] Degree sequence: Havel–Hakimi, Erdős–Gallai và parity của tổng bậc.
- [ ] Treewidth/pathwidth — R: bags, boundary state và điều kiện connectedness của các bag chứa cùng một đỉnh.

<!-- study:17.2:start -->
<a id="practice-17-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-chordal_graph_recognition — Chordal Graph Recognition](https://judge.yosupo.jp/problem/chordal_graph_recognition) | Một nhánh | Nhánh chordal graph và perfect elimination ordering. | — | Chưa làm |  |
| 2 | [LC-dominatortree — Dominator Tree](https://judge.yosupo.jp/problem/dominatortree) | Một nhánh | Nhánh dominator trên đồ thị có nguồn. | — | Chưa làm |  |
| 3 | [LC-counting_c4 — Counting $C _ 4$'s](https://judge.yosupo.jp/problem/counting_c4) | Một nhánh | Nhánh đếm chu trình ngắn bằng phân loại degree nặng/nhẹ. | — | Chưa làm |  |

<!-- note:17.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:17.2:end -->
<!-- study:17.2:end -->

### 17.3. Đếm và thuật toán nâng cao — S/R

- [ ] Matrix–Tree theorem cho cây khung và các biến thể directed/weighted phù hợp.
- [ ] BEST theorem — R: đếm Euler tours có hướng dưới giả thiết Euler và quy ước gắn nhãn rõ ràng.
- [ ] Chromatic polynomial và deletion–contraction như công cụ lý thuyết/thuật toán mũ.
- [ ] Karger/Karger–Stein randomized min-cut; xác suất thành công và lặp độc lập.
- [ ] Determinant/Pfaffian và perfect matching — R: chỉ áp dụng công thức chuyên biệt với đúng lớp đồ thị.
- [ ] Fully dynamic connectivity — R: spanning forest động, replacement edge và phân tầng cạnh.

<!-- study:17.3:start -->
<a id="practice-17-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-counting_spanning_tree_undirected — Counting Spanning Trees (Undirected)](https://judge.yosupo.jp/problem/counting_spanning_tree_undirected) | Một nhánh | Matrix-Tree theorem và determinant. | — | Chưa làm |  |
| 2 | [LC-counting_eulerian_circuits — Counting Eulerian Circuits](https://judge.yosupo.jp/problem/counting_eulerian_circuits) | Một nhánh | Nhánh BEST theorem; đọc kỹ quy ước đếm của đề. | — | Chưa làm |  |
| 3 | [LC-chromatic_polynomial — Chromatic Polynomial](https://judge.yosupo.jp/problem/chromatic_polynomial) | Một nhánh | Nhánh đếm tô màu dưới dạng đa thức. | — | Chưa làm |  |

<!-- note:17.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:17.3:end -->
<!-- study:17.3:end -->

**Tài liệu:** [CP-Algorithms — Edge/Vertex Connectivity](https://cp-algorithms.com/graph/edge_vertex_connectivity.html), [Kirchhoff](https://cp-algorithms.com/graph/kirchhoff-theorem.html), [Planar faces](https://cp-algorithms.com/geometry/planar.html). X1 `document!39–41` gợi ý thêm degree sequence, cactus và biconnected components; các nhánh R ở đây là phần mở rộng biên soạn thêm.

<a id="k18"></a>

## 18. Số học: từ đồng dư đến hàm nhân tính và tổng số học

**Tiên quyết:** 01–03; bổ sung tích chập ở 21 khi cần tăng tốc. **Đích hiểu:** chọn thuật toán theo miền số, miền truy vấn và các điều kiện chia hết.

### 18.1. Nền tảng số học — N/C

- [ ] Euclid, extended Euclid, Bézout và linear Diophantine equation.
- [ ] Gcd/lcm, valuation v_p(n), phân tích thừa số và số lượng/tổng ước.
- [ ] Prime sieve, smallest prime factor, linear sieve và segmented sieve.
- [ ] Sàng đồng thời φ, μ, số ước và tổng ước bằng truy hồi theo prime factor nhỏ nhất.
- [ ] Binary exponentiation, phép nhân modulo an toàn và lũy thừa với số mũ rất lớn.
- [ ] Fermat/Euler/Carmichael: kiểm tra điều kiện nguyên tố/coprime trước khi giảm số mũ.
- [ ] Modular inverse bằng extended Euclid; inverse tồn tại khi gcd(a,m)=1.
- [ ] Batch inverse và inverse 1..N khi điều kiện modulo phù hợp.
- [ ] CRT coprime, generalized CRT và kiểm tra hai phần dư tương thích modulo gcd.

<!-- study:18.1:start -->
<a id="practice-18-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1095 — Exponentiation](https://cses.fi/problemset/task/1095) | Trực tiếp | Powmod và kiểm tra kiểu số ở phép nhân. | — | Chưa làm |  |
| 2 | [LC-enumerate_primes — Enumerate Primes](https://judge.yosupo.jp/problem/enumerate_primes) | Trực tiếp | Prime sieve, biểu diễn kết quả và giới hạn bộ nhớ. | — | Chưa làm |  |
| 3 | [LC-sum_of_floor_of_linear — Sum of Floor of Linear](https://judge.yosupo.jp/problem/sum_of_floor_of_linear) | Trực tiếp | Euclidean floor_sum và xử lý quotient/remainder. | — | Chưa làm |  |

<!-- note:18.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:18.1:end -->
<!-- study:18.1:end -->

### 18.2. Prime và nhóm nhân — C/S

- [ ] Miller–Rabin; bộ base xác định cho miền 64-bit phải được chọn từ kết quả đã chứng minh.
- [ ] Pollard–Rho/Brent: random polynomial, gcd và retry khi phân tích thất bại.
- [ ] Pollard p−1 và trial division như các chiến lược khác theo cấu trúc thừa số.
- [ ] Primitive root, order của phần tử và điều kiện tồn tại căn nguyên thủy.
- [ ] BSGS cho discrete logarithm; extended BSGS khi a và modulo không coprime.
- [ ] Quadratic residue, Euler criterion, Legendre/Jacobi symbol.
- [ ] Tonelli–Shanks cho căn bậc hai modulo prime lẻ; modulo hợp số cần xử lý khác.
- [ ] Discrete roots và quy về log trong nhóm nhân phù hợp.
- [ ] Barrett/Montgomery reduction — S/R: điều kiện của modulus và lợi ích khi lặp nhiều phép nhân.

<!-- study:18.2:start -->
<a id="practice-18-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-primality_test — Primality Test](https://judge.yosupo.jp/problem/primality_test) | Trực tiếp | Miller-Rabin với bộ base đúng miền số. | — | Chưa làm |  |
| 2 | [LC-factorize — Factorize](https://judge.yosupo.jp/problem/factorize) | Trực tiếp | Pollard-Rho/Brent kết hợp kiểm tra prime và retry. | — | Chưa làm |  |
| 3 | [LC-discrete_logarithm_mod — Discrete Logarithm](https://judge.yosupo.jp/problem/discrete_logarithm_mod) | Một nhánh | Nhánh discrete log, gồm trường hợp không coprime. | — | Chưa làm |  |

<!-- note:18.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:18.2:end -->
<!-- study:18.2:end -->

### 18.3. Hàm nhân tính, Möbius và chia block thương — C/S

- [ ] Arithmetic function, multiplicative khác completely multiplicative.
- [ ] Dirichlet convolution và các phần tử đặc biệt 1, id, ε, μ, φ.
- [ ] Möbius inversion trên quan hệ chia hết; viết rõ hàm nào đang được cộng qua ước.
- [ ] Gcd/lcm sums, đếm coprime và chuyển điều kiện gcd bằng μ.
- [ ] Floor-quotient grouping: những đoạn l..r có cùng floor(N/i), số thương khác nhau O(√N).
- [ ] Euclidean `floor_sum`: tổng floor((a·i+b)/m) và phép biến đổi theo quotient/remainder.
- [ ] Hyperbola method và đổi thứ tự tổng để giảm một vòng duyệt theo ước.
- [ ] Summatory φ/μ và memoization trên tập giá trị floor(N/i).
- [ ] Du Jiao sieve — S/R: lấy convolution để dựng truy hồi tổng tích lũy, chọn ngưỡng tiền xử lý.
- [ ] Min_25 sieve — R: tổng hàm nhân tính với hành vi tại prime phù hợp; đây không phải sàng tổng quát dùng được cho mọi hàm.
- [ ] Prime counting, Legendre/Meissel/Lehmer — R: phân biệt đếm prime với liệt kê toàn bộ prime.

<!-- study:18.3:start -->
<a id="practice-18-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-enumerate_quotients — Enumerate Quotients](https://judge.yosupo.jp/problem/enumerate_quotients) | Bước đệm | Đệm: liệt kê các floor(N/i) khác nhau theo block. | — | Chưa làm |  |
| 2 | [LC-sum_of_totient_function — Sum of Totient Function](https://judge.yosupo.jp/problem/sum_of_totient_function) | Trực tiếp | Tổng phi bằng sàng và truy hồi kiểu Du Jiao. | — | Chưa làm |  |
| 3 | [LC-sum_of_multiplicative_function_large — Sum of Multiplicative Function(Large)](https://judge.yosupo.jp/problem/sum_of_multiplicative_function_large) | Một nhánh | Nhánh tổng hàm nhân tính lớn, điều kiện để dùng Min_25 hoặc kỹ thuật tương ứng. | — | Chưa làm |  |

<!-- note:18.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:18.3:end -->
<!-- study:18.3:end -->

### 18.4. Phân số và toán rời rạc bổ sung — C/S/R

- [ ] Continued fractions, convergents và rational approximation.
- [ ] Stern–Brocot/Farey, mediant và tìm phân số trong khoảng có ràng buộc mẫu số.
- [ ] Pell equation — R: liên hệ với continued fractions của căn không chính phương.
- [ ] Generalized discrete exponentiation với modulo không coprime; không tự động dùng Euler tower giản lược.
- [ ] Số nguyên lớn: biểu diễn cơ số, nhân/chia và khi nào `__int128` đã đủ.
- [ ] p-adic valuation của factorial/binomial; Legendre và Kummer như hai cách nhìn bổ sung.

<!-- study:18.4:start -->
<a id="practice-18-4"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-addition_of_big_integers — Addition of Big Integers](https://judge.yosupo.jp/problem/addition_of_big_integers) | Một nhánh | Nhánh big integers: biểu diễn cơ số và cộng có carry. | — | Chưa làm |  |
| 2 | [LC-rational_approximation — Rational Approximation](https://judge.yosupo.jp/problem/rational_approximation) | Một nhánh | Nhánh xấp xỉ phân số có giới hạn mẫu số. | — | Chưa làm |  |
| 3 | [LC-stern_brocot_tree — Stern–Brocot Tree](https://judge.yosupo.jp/problem/stern_brocot_tree) | Một nhánh | Nhánh Stern-Brocot, mediant và bước nhảy theo continued fractions. | — | Chưa làm |  |

<!-- note:18.4:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:18.4:end -->
<!-- study:18.4:end -->

**Tài liệu:** các link sàng, kiểm tra nguyên tố, powmod, inverse trong X2 `Danh sách Thuật toán!52–64`; [CP-Algorithms — Factorization](https://cp-algorithms.com/algebra/factorization.html), [CRT](https://cp-algorithms.com/algebra/chinese-remainder-theorem.html), [Discrete Log](https://cp-algorithms.com/algebra/discrete-log.html). Đọc thêm [OI Wiki — Du Jiao](https://en.oi-wiki.org/math/du/) và [Min_25](https://en.oi-wiki.org/math/min-25/); một số trang thuộc nhánh English vẫn có nội dung tiếng Trung.

<a id="k19"></a>

## 19. Tổ hợp, hoán vị, đối xứng và đếm nâng cao

**Tiên quyết:** 01, 10 và số học modulo ở 18. **Đích hiểu:** xác định đối tượng đếm và nhóm đối xứng trước khi chọn công thức.

### 19.1. Đếm cơ bản và những dãy kinh điển — N/C

- [ ] Rule of sum/product, hoán vị, chỉnh hợp, tổ hợp và multinomial.
- [ ] Stars and bars với cận dưới/cận trên; đưa cận trên vào inclusion–exclusion.
- [ ] Binomial identities, Vandermonde và hockey-stick qua đếm đôi hoặc hệ số đa thức.
- [ ] Derangement, Catalan, ballot numbers và reflection principle.
- [ ] Stirling hai loại, Bell numbers, partitions và Eulerian numbers.
- [ ] Stirling numbers khác số phân hoạch nguyên: phân biệt phần tử có nhãn và tổng kích thước.
- [ ] Ranking/unranking permutation/combination; factorial number system và Fenwick.
- [ ] Inversion sequence/Lehmer code và chuyển ràng buộc hoán vị sang đếm.

<!-- study:19.1:start -->
<a id="practice-19-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1079 — Binomial Coefficients](https://cses.fi/problemset/task/1079) | Trực tiếp | Binomial modulo prime, factorial và inverse factorial. | — | Chưa làm |  |
| 2 | [LC-montmort_number_mod — Montmort Number](https://judge.yosupo.jp/problem/montmort_number_mod) | Một nhánh | Nhánh derangement và recurrence đếm hoán vị không điểm cố định. | — | Chưa làm |  |
| 3 | [LC-stirling_number_of_the_second_kind — Stirling Number of the Second Kind](https://judge.yosupo.jp/problem/stirling_number_of_the_second_kind) | Một nhánh | Nhánh Stirling số loại hai và đếm phân hoạch tập có nhãn. | — | Chưa làm |  |

<!-- note:19.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:19.1:end -->
<!-- study:19.1:end -->

### 19.2. Modulo và biến đổi tổ hợp — C/S

- [ ] Factorial/inverse factorial khi modulo prime và miền factorial chưa chứa prime.
- [ ] Lucas cho modulo prime; generalized binomial modulo prime power rồi CRT.
- [ ] Tách p-adic valuation khỏi phần coprime khi tính factorial/binomial modulo hợp số.
- [ ] Inclusion–exclusion trên tập bị cấm; chuyển sang subset zeta/Möbius khi N nhỏ.
- [ ] Binomial transform/inversion và đổi cơ sở giữa monomial, falling factorial.
- [ ] Finite differences: đa thức bậc d có sai phân bậc d+1 bằng 0.
- [ ] Faulhaber/Bernoulli và nội suy tổng lũy thừa; điều kiện chia trong trường modulo.
- [ ] Chuỗi ngoặc, lattice paths và đường không vượt biên bằng phản xạ/DP.

<!-- study:19.2:start -->
<a id="practice-19-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-binomial_coefficient_prime_mod — Binomial Coefficient (Prime Mod)](https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod) | Trực tiếp | Binomial modulo prime với miền tham số của đề. | — | Chưa làm |  |
| 2 | [LC-binomial_coefficient — Binomial Coefficient](https://judge.yosupo.jp/problem/binomial_coefficient) | Trực tiếp | Modulo không nhất thiết prime; tách prime powers và CRT. | — | Chưa làm |  |
| 3 | [LC-polynomial_taylor_shift — Polynomial Taylor Shift](https://judge.yosupo.jp/problem/polynomial_taylor_shift) | Một nhánh | Nhánh biến đổi tổ hợp bằng factorial và convolution; cần chương 21. | — | Chưa làm |  |

<!-- note:19.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:19.2:end -->
<!-- study:19.2:end -->

### 19.3. Đối xứng và các định lý đếm cấu trúc — S/R

- [ ] Group action, orbit, stabilizer và vì sao chia tổng số cấu hình cho |G| thường sai khi orbit không đều.
- [ ] Burnside: trung bình số cấu hình bất động của từng phép biến đổi.
- [ ] Pólya/cycle index — S/R: gắn trọng số màu theo chu trình hoán vị.
- [ ] Necklace/bracelet: quay và quay+kết hợp phản xạ là hai nhóm khác nhau.
- [ ] Cayley/Prüfer cho cây gắn nhãn; constraints về degree và số lần xuất hiện trong Prüfer code.
- [ ] Matrix–Tree, determinant có trọng số và đếm spanning tree.
- [ ] Lindström–Gessel–Viennot — S/R: determinant cho những họ đường đi không giao dưới giả thiết phù hợp.
- [ ] Exponential formula cho cấu trúc gắn nhãn là tập các component; cần EGF ở 22.
- [ ] Partition/Young tableaux/hook-length — R: các mô hình có cấu trúc đủ đặc biệt, không phải công thức chung cho mọi poset.

<!-- study:19.3:start -->
<a id="practice-19-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-2209 — Counting Necklaces](https://cses.fi/problemset/task/2209) | Trực tiếp | Burnside cho các cấu hình quay vòng. | — | Chưa làm |  |
| 2 | [CSES-2210 — Counting Grids](https://cses.fi/problemset/task/2210) | Trực tiếp | Đếm cấu hình bất động dưới phép quay của lưới. | — | Chưa làm |  |
| 3 | [LC-counting_spanning_tree_directed — Counting Spanning Trees (Directed)](https://judge.yosupo.jp/problem/counting_spanning_tree_directed) | Một nhánh | Nhánh đếm cấu trúc bằng directed Matrix-Tree theorem. | — | Chưa làm |  |

<!-- note:19.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:19.3:end -->
<!-- study:19.3:end -->

**Tài liệu:** [CF — Combinatorics Study Notes](https://codeforces.com/blog/entry/110376) ở X1 `document!20`; [CP-Algorithms — Binomial](https://cp-algorithms.com/combinatorics/binomial-coefficients.html), [Burnside/Pólya](https://cp-algorithms.com/combinatorics/burnside.html), [Kirchhoff](https://cp-algorithms.com/graph/kirchhoff-theorem.html).

<a id="k20"></a>

## 20. Đại số tuyến tính, không gian XOR và đối ngẫu tuyến tính

**Tiên quyết:** 18 về trường modulo và nghịch đảo; 01 về chứng minh. **Đích hiểu:** phân biệt tính toán trên số thực, trường hữu hạn và vành modulo hợp số.

### 20.1. Vector, ma trận và khử Gauss — C

- [ ] Linear independence, span, basis, rank, kernel và image.
- [ ] Gaussian/Gauss–Jordan elimination: vô nghiệm, nghiệm duy nhất hoặc họ nghiệm.
- [ ] Pivoting trên số thực; threshold phụ thuộc thang đo, không chỉ một epsilon áp cho mọi bước.
- [ ] Gauss modulo prime; inverse pivot chỉ hợp lệ với phần tử khác 0 trong trường.
- [ ] Modulo hợp số: pivot khác 0 vẫn có thể không khả nghịch; không dùng Gauss trường một cách máy móc.
- [ ] Determinant, dấu khi đổi hàng, inverse matrix và rank.
- [ ] Fraction-free/Bareiss — R: hướng giữ số nguyên khi cần determinant chính xác.
- [ ] Sparse matrix và chi phí thực tế theo cấu trúc thay vì chỉ kích thước hình vuông.

<!-- study:20.1:start -->
<a id="practice-20-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-system_of_linear_equations — System of Linear Equations](https://judge.yosupo.jp/problem/system_of_linear_equations) | Trực tiếp | Gauss trên trường modulo; phân loại số nghiệm. | — | Chưa làm |  |
| 2 | [LC-matrix_det — Determinant of Matrix](https://judge.yosupo.jp/problem/matrix_det) | Trực tiếp | Determinant và dấu khi đổi hàng. | — | Chưa làm |  |
| 3 | [LC-inverse_matrix — Inverse Matrix](https://judge.yosupo.jp/problem/inverse_matrix) | Trực tiếp | Gauss-Jordan, ma trận suy biến và inverse. | — | Chưa làm |  |

<!-- note:20.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:20.1:end -->
<!-- study:20.1:end -->

### 20.2. XOR basis và tổ hợp tuyến tính — C/S

- [ ] Gaussian elimination trên F₂ bằng XOR, basis theo bit cao hoặc thấp nhất.
- [ ] Kiểm tra biểu diễn được, maximize/minimize XOR và đếm số tổ hợp độc lập.
- [ ] Kth distinct XOR cần chuẩn hóa basis và làm rõ việc có tính tập rỗng/giá trị trùng.
- [ ] Linear dependence và số cách biểu diễn một vector trong span.
- [ ] Range/persistent/rollback XOR basis; gắn thời điểm hoặc vị trí để lọc những vector hợp lệ.
- [ ] Cycle XOR basis trên đồ thị: spanning tree + XOR chu trình cơ sở.
- [ ] Bitset Gaussian elimination cho hệ lớn trên F₂; tích hợp word-level parallelism.

<!-- study:20.2:start -->
<a id="practice-20-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-system_of_linear_equations_mod_2 — System of Linear Equations (Mod 2)](https://judge.yosupo.jp/problem/system_of_linear_equations_mod_2) | Trực tiếp | Basis tuyến tính F2 bằng XOR. | — | Chưa làm |  |
| 2 | [CF-845G — Shortest Path Problem?](https://codeforces.com/problemset/problem/845/G) | Trực tiếp | Cycle XOR basis để tối ưu XOR trên đường đi. | 2300 | Chưa làm |  |
| 3 | [LC-intersection_of_f2_vector_spaces — Intersection of $\mathbb{F}_{2}$ vector spaces](https://judge.yosupo.jp/problem/intersection_of_f2_vector_spaces) | Trực tiếp | Giao hai không gian vector trên F2. | — | Chưa làm |  |

<!-- note:20.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:20.2:end -->
<!-- study:20.2:end -->

### 20.3. Đại số trong thuật toán — S/R

- [ ] Matrix exponentiation trên semiring: arithmetic, boolean, min-plus; phép nhân phải đúng đại số.
- [ ] Characteristic/minimal polynomial và Cayley–Hamilton cho lũy thừa ma trận.
- [ ] Vandermonde matrix, polynomial evaluation và interpolation.
- [ ] Rank-one update, determinant lemma/Sherman–Morrison khi điều kiện khả nghịch được giữ.
- [ ] Linear programming — R: feasible region, primal/dual và complementary slackness.
- [ ] Simplex — R: cơ chế pivot, degeneracy và độ ổn định; không dựa vào một cận đa thức worst-case chung.
- [ ] Total unimodularity — R: khi nghiệm LP nguyên và liên hệ mạng/assignment.
- [ ] Tutte matrix/randomized rank và Schwartz–Zippel để kiểm soát lỗi đánh giá đại số.

<!-- study:20.3:start -->
<a id="practice-20-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-characteristic_polynomial — Characteristic Polynomial](https://judge.yosupo.jp/problem/characteristic_polynomial) | Một nhánh | Nhánh characteristic polynomial của ma trận. | — | Chưa làm |  |
| 2 | [LC-sparse_matrix_det — Determinant of Sparse Matrix](https://judge.yosupo.jp/problem/sparse_matrix_det) | Một nhánh | Nhánh black-box/sparse linear algebra và phép chiếu ngẫu nhiên. | — | Chưa làm |  |
| 3 | [LC-pfaffian_of_matrix — Pfaffian of Matrix](https://judge.yosupo.jp/problem/pfaffian_of_matrix) | Một nhánh | Nhánh Pfaffian; không phải determinant thường. | — | Chưa làm |  |

<!-- note:20.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:20.3:end -->
<!-- study:20.3:end -->

**Tài liệu:** [CP-Algorithms — Gauss](https://cp-algorithms.com/linear_algebra/linear-system-gauss.html), [Determinant](https://cp-algorithms.com/linear_algebra/determinant-gauss.html), [OI Wiki — XOR/Linear Basis](https://en.oi-wiki.org/math/basis/). X2 `Danh sách Thuật toán!66` có khử Gauss, và `!112` có nhân ma trận.

<a id="k21"></a>

## 21. FFT, NTT và những loại tích chập

**Tiên quyết:** 18, 19, 20; biết vector phức hoặc trường hữu hạn. **Đích hiểu:** xác định đúng đại số chỉ số trước khi áp một phép biến đổi nhanh.

### 21.1. Tích chập và Fourier — C/S

- [ ] Convolution `c[k]=Σ a[i]b[k-i]`; phân biệt với correlation và vai trò của đảo dãy.
- [ ] DFT/IDFT, root of unity, orthogonality và chuyển nhân đa thức sang nhân pointwise.
- [ ] Cooley–Tukey, butterfly, bit-reversal và inverse normalization.
- [ ] Linear convolution cần padding đủ để không bị circular aliasing.
- [ ] FFT số phức: rounding, coefficient splitting và tích lũy sai số.
- [ ] NTT: độ dài biến đổi phải chia p−1 và cần root có đúng order.
- [ ] Arbitrary-mod convolution bằng nhiều NTT prime + CRT; phải đủ miền khôi phục hoặc có cách tách hệ số phù hợp.
- [ ] Large-integer multiplication, correlation/đếm chênh lệch và polynomial product tree.

<!-- study:21.1:start -->
<a id="practice-21-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-convolution_mod — Convolution](https://judge.yosupo.jp/problem/convolution_mod) | Trực tiếp | NTT và padding cho linear convolution. | — | Chưa làm |  |
| 2 | [LC-convolution_mod_1000000007 — Convolution (Mod 1,000,000,007)](https://judge.yosupo.jp/problem/convolution_mod_1000000007) | Trực tiếp | Convolution modulo không thuận NTT trực tiếp. | — | Chưa làm |  |
| 3 | [LC-convolution_mod_2_64 — Convolution (Mod 2^64)](https://judge.yosupo.jp/problem/convolution_mod_2_64) | Trực tiếp | Convolution với miền hệ số lớn; kiểm soát khôi phục và overflow. | — | Chưa làm |  |

<!-- note:21.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:21.1:end -->
<!-- study:21.1:end -->

### 21.2. Các phép biến đổi không phải FFT thường — S

- [ ] OR/AND convolution bằng subset/superset zeta transform.
- [ ] XOR convolution bằng Walsh–Hadamard transform; phép nghịch đảo cần điều kiện chia phù hợp.
- [ ] Subset convolution cần ràng buộc hai tập rời; khác OR convolution cho phép giao nhau.
- [ ] Ranked zeta transform và subset convolution cỡ O(N²·2^N) trong mô hình chuẩn.
- [ ] Gcd/lcm convolution qua divisor/multiple zeta và Möbius inversion.
- [ ] Dirichlet convolution theo tích chỉ số, không phải convolution theo tổng chỉ số.
- [ ] Cyclic/negacyclic convolution và phép tính trong vành modulo `x^N−1`/`x^N+1`.
- [ ] Multidimensional convolution: encoding chỉ số, padding từng chiều và tránh carry sang chiều khác.
- [ ] Min-plus/max-plus convolution cần thuật toán riêng; Fourier không biến min thành nhân pointwise thường.

<!-- study:21.2:start -->
<a id="practice-21-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-bitwise_and_convolution — Bitwise And Convolution](https://judge.yosupo.jp/problem/bitwise_and_convolution) | Trực tiếp | AND convolution qua superset zeta/Mobius. | — | Chưa làm |  |
| 2 | [LC-bitwise_xor_convolution — Bitwise Xor Convolution](https://judge.yosupo.jp/problem/bitwise_xor_convolution) | Trực tiếp | Walsh-Hadamard và phép chuẩn hóa nghịch đảo. | — | Chưa làm |  |
| 3 | [LC-subset_convolution — Subset Convolution](https://judge.yosupo.jp/problem/subset_convolution) | Trực tiếp | Ranked zeta để yêu cầu hai tập chỉ số rời nhau. | — | Chưa làm |  |

<!-- note:21.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:21.2:end -->
<!-- study:21.2:end -->

### 21.3. Kỹ thuật tăng tốc kết hợp — S/R

- [ ] CDQ convolution cho một số truy hồi online với kernel đã biết.
- [ ] Divide-and-conquer FFT cho các nhóm đóng góp có thứ tự hoặc kích thước khác nhau.
- [ ] Small/large convolution và đặt ngưỡng brute force để giảm hằng số.
- [ ] Bluestein/chirp-Z cho đánh giá trên cấp số nhân hoặc chiều dài không thuận tiện — S/R.
- [ ] Multipoint evaluation bằng product/remainder tree; liên hệ với 22.
- [ ] Truncated convolution và Newton doubling: chỉ cần hệ số đến một độ chính xác xác định.

<!-- study:21.3:start -->
<a id="practice-21-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-product_of_polynomial_sequence — Product of Polynomial Sequence](https://judge.yosupo.jp/problem/product_of_polynomial_sequence) | Trực tiếp | Product tree, chia để trị và convolution theo kích thước. | — | Chưa làm |  |
| 2 | [LC-multipoint_evaluation — Multipoint Evaluation](https://judge.yosupo.jp/problem/multipoint_evaluation) | Trực tiếp | Product/remainder tree đánh giá nhiều điểm. | — | Chưa làm |  |
| 3 | [LC-multipoint_evaluation_on_geometric_sequence — Multipoint Evaluation (Geometric Sequence)](https://judge.yosupo.jp/problem/multipoint_evaluation_on_geometric_sequence) | Một nhánh | Nhánh đánh giá trên cấp số nhân bằng chirp-Z. | — | Chưa làm |  |

<!-- note:21.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:21.3:end -->
<!-- study:21.3:end -->

**Tài liệu:** [CP-Algorithms — FFT/NTT](https://cp-algorithms.com/algebra/fft.html), [Operations on Polynomials and Series](https://cp-algorithms.com/algebra/polynomial.html), [CF — Tổng mục các tutorial tích chập](https://codeforces.com/blog/entry/91363). Các nhánh AND/OR/XOR và subset cần đọc như những phép biến đổi riêng.

<a id="k22"></a>

## 22. Đa thức, chuỗi lũy thừa hình thức, hàm sinh và truy hồi

**Tiên quyết:** 18–21; lý thuyết DP đếm ở 10. **Đích hiểu:** xem một đối tượng đếm qua hệ số, rồi chuyển quan hệ tổ hợp thành phương trình đại số.

### 22.1. Đa thức và FPS — S

- [ ] Polynomial khác formal power series; tính toán modulo x^N nghĩa là giữ độ chính xác N hệ số.
- [ ] Derivative/integral hình thức; các mẫu số cần khả nghịch trong trường đang dùng.
- [ ] Series inverse khi hằng số khác 0; Newton doubling tăng gấp đôi độ chính xác.
- [ ] Logarithm với hằng số chuẩn hóa 1; exponential với hằng số đầu vào 0.
- [ ] FPS power: tách bậc nhỏ nhất khác 0, hệ số dẫn và phần hằng 1.
- [ ] Square root: valuation chẵn, tồn tại căn hệ số đầu và chọn nhánh phù hợp.
- [ ] Polynomial division/remainder bằng reverse + series inverse.
- [ ] Taylor shift và convolution sau khi nhân/chia factorial trong miền được phép.
- [ ] Multipoint evaluation và interpolation; các điểm phân biệt để Vandermonde khả nghịch.
- [ ] Composition/reversion — R: hằng số và hệ số tuyến tính quyết định khả năng đảo hợp thành.
- [ ] FPS trong characteristic p: không mặc định log/exp/integral hợp lệ khi độ dài chạm p.

<!-- study:22.1:start -->
<a id="practice-22-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-inv_of_formal_power_series — Inv of Formal Power Series](https://judge.yosupo.jp/problem/inv_of_formal_power_series) | Trực tiếp | Series inverse và Newton doubling. | — | Chưa làm |  |
| 2 | [LC-log_of_formal_power_series — Log of Formal Power Series](https://judge.yosupo.jp/problem/log_of_formal_power_series) | Trực tiếp | Log FPS bằng derivative, inverse và integral. | — | Chưa làm |  |
| 3 | [LC-exp_of_formal_power_series — Exp of Formal Power Series](https://judge.yosupo.jp/problem/exp_of_formal_power_series) | Trực tiếp | Exp FPS và Newton iteration với chuẩn hóa hệ số hằng. | — | Chưa làm |  |

<!-- note:22.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:22.1:end -->
<!-- study:22.1:end -->

### 22.2. Hàm sinh và phương pháp hệ số — C/S/R

- [ ] OGF: hệ số đếm theo kích thước, phép nhân biểu diễn phân rã theo tổng kích thước.
- [ ] EGF: chia factorial cho cấu trúc có nhãn; không dùng OGF/EGF thay nhau mà giữ nguyên phép ghép.
- [ ] Sequence, set, multiset, product và composition dưới đúng lớp cấu trúc.
- [ ] Đánh dấu biến phụ để đếm số component, số nhóm hoặc một thống kê của đối tượng.
- [ ] Đạo hàm theo biến đánh dấu để lấy tổng thống kê/moment khi mô hình phù hợp.
- [ ] Rational generating function và linear recurrence hệ số hằng.
- [ ] Lagrange inversion — S/R: lấy hệ số của hàm định nghĩa ngầm, nêu rõ dạng phương trình.
- [ ] Roots-of-unity filter cho điều kiện đồng dư của chỉ số; cần căn có order phù hợp.
- [ ] Exponential formula, Stirling/Bell và convolution có factorial.
- [ ] Bivariate/multivariate generating functions — R: kiểm soát số chiều và độ phức tạp cắt cụt.

<!-- study:22.2:start -->
<a id="practice-22-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-partition_function — Partition Function](https://judge.yosupo.jp/problem/partition_function) | Một nhánh | Nhánh OGF cho phân hoạch nguyên. | — | Chưa làm |  |
| 2 | [LC-bell_number — Bell Number](https://judge.yosupo.jp/problem/bell_number) | Một nhánh | Nhánh EGF cho phân hoạch tập có nhãn. | — | Chưa làm |  |
| 3 | [LC-sharp_p_subset_sum — $\#_p$ Subset Sum](https://judge.yosupo.jp/problem/sharp_p_subset_sum) | Một nhánh | Đếm subset sum bằng generating function và FPS. | — | Chưa làm |  |

<!-- note:22.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:22.2:end -->
<!-- study:22.2:end -->

### 22.3. Truy hồi tuyến tính và hệ số xa — S

- [ ] Matrix exponentiation cho recurrence bậc K; cận O(K³ log N) với nhân ma trận thường.
- [ ] Kitamasa/polynomial reduction: tính x^N modulo characteristic polynomial, thường O(K² log N).
- [ ] Berlekamp–Massey trên một trường: tìm recurrence tối thiểu từ dãy quan sát, không tự bảo đảm mô hình nếu dữ liệu chỉ là prefix hữu hạn tùy ý.
- [ ] Số lượng mẫu đủ khi đã biết dãy tuân recurrence bậc bị chặn; tách suy luận mô hình khỏi chứng minh.
- [ ] Bostan–Mori để lấy hệ số thứ N của P/Q bằng convolution và giảm chỉ số.
- [ ] Recurrence không thuần nhất: thêm chiều hoặc biến đổi về hệ thuần nhất.
- [ ] Tổng prefix của dãy recurrence, nhiều query N và tiền xử lý theo mô hình query.
- [ ] Black-box linear algebra/Wiedemann — R: truy hồi của scalar projections và vai trò ngẫu nhiên.

<!-- study:22.3:start -->
<a id="practice-22-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-find_linear_recurrence — Find Linear Recurrence](https://judge.yosupo.jp/problem/find_linear_recurrence) | Trực tiếp | Berlekamp-Massey và recurrence tối thiểu trên trường. | — | Chưa làm |  |
| 2 | [LC-kth_term_of_linearly_recurrent_sequence — Kth term of Linearly Recurrent Sequence](https://judge.yosupo.jp/problem/kth_term_of_linearly_recurrent_sequence) | Trực tiếp | Kitamasa hoặc Bostan-Mori để lấy hệ số xa. | — | Chưa làm |  |
| 3 | [LC-consecutive_terms_of_linear_recurrent_sequence — Consecutive Terms of Linear Recurrent Sequence](https://judge.yosupo.jp/problem/consecutive_terms_of_linear_recurrent_sequence) | Trực tiếp | Nhiều hệ số liên tiếp của recurrence, tái sử dụng tính toán đa thức. | — | Chưa làm |  |

<!-- note:22.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:22.3:end -->
<!-- study:22.3:end -->

**Tài liệu từ Excel:** [CF — Generating Functions, phần 1](https://codeforces.com/blog/entry/77468), [phần 2](https://codeforces.com/blog/entry/77551), ở X1 `document!21–22`. Bổ sung [CP-Algorithms — Polynomial/FPS](https://cp-algorithms.com/algebra/polynomial.html), [CF — Berlekamp–Massey](https://codeforces.com/blog/entry/61306), [CF — Kitamasa](https://codeforces.com/blog/entry/88760).

<a id="k23"></a>

## 23. Xác suất, kỳ vọng, quá trình ngẫu nhiên và thuật toán xác suất

**Tiên quyết:** 19; 10 và 20 cho expectation DP/hệ phương trình. **Đích hiểu:** phân biệt độc lập, điều kiện hóa, tính tuyến tính và các giả thiết để kỳ vọng hữu hạn.

### 23.1. Xác suất và biến ngẫu nhiên — N/C

- [ ] Sample space, event, conditional probability, Bayes và total probability.
- [ ] Independence từng cặp khác mutual independence; không suy độc lập chỉ từ covariance bằng 0.
- [ ] Bernoulli, binomial, geometric, hypergeometric; chọn phân phối theo có/không hoàn lại.
- [ ] Indicator variables và linearity of expectation không cần độc lập.
- [ ] Tail-sum formula cho biến nguyên không âm; đổi thứ tự tổng khi điều kiện phù hợp.
- [ ] Variance, covariance, second moment và khi nào các hạng chéo triệt tiêu.
- [ ] Symmetry arguments và phân biệt phân bố đều trên cấu hình với phân bố đều trên quỹ đạo.

<!-- study:23.1:start -->
<a id="practice-23-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1725 — Dice Probability](https://cses.fi/problemset/task/1725) | Trực tiếp | Phân phối tổng xúc xắc và xác suất theo trạng thái. | — | Chưa làm |  |
| 2 | [CF-476B — Dreamoon and WiFi](https://codeforces.com/problemset/problem/476/B) | Trực tiếp | Đếm các khả năng và phân phối số lựa chọn ngẫu nhiên. | 1300 | Chưa làm |  |
| 3 | [CSES-1727 — Candy Lottery](https://cses.fi/problemset/task/1727) | Trực tiếp | Kỳ vọng maximum bằng phân phối/tail sums. | — | Chưa làm |  |

<!-- note:23.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:23.1:end -->
<!-- study:23.1:end -->

### 23.2. Kỳ vọng động và Markov chain — C/S

- [ ] First-step analysis: tách một bước chuyển rồi lập phương trình kỳ vọng.
- [ ] Self-loop trong kỳ vọng; chuyển E cùng trạng thái sang vế trái thay vì đệ quy vô hạn.
- [ ] Absorbing Markov chain: trạng thái hấp thụ, transient state và điều kiện hấp thụ xác suất 1.
- [ ] Hệ phương trình kỳ vọng thời gian đến, xác suất chạm và số lần thăm.
- [ ] Stationary distribution khác phân phối tại thời gian hữu hạn; cần giả thiết phù hợp để hội tụ.
- [ ] Random walk trên đồ thị; reversibility, electrical network/effective resistance — S/R.
- [ ] Coupon collector, waiting time và linearity theo giai đoạn.
- [ ] Kỳ vọng được tính modulo chỉ khi những mẫu số cần dùng khả nghịch; đây là biểu diễn đại số, không còn thứ tự xác suất thực.

<!-- study:23.2:start -->
<a id="practice-23-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-148D — Bag of mice](https://codeforces.com/problemset/problem/148/D) | Trực tiếp | First-step probability DP và phân biệt lượt hai người. | 1800 | Chưa làm |  |
| 2 | [CSES-1726 — Moving Robots](https://cses.fi/problemset/task/1726) | Trực tiếp | Markov transitions nhiều bước và indicator cho số ô trống. | — | Chưa làm |  |
| 3 | [CF-24D — Broken robot](https://codeforces.com/problemset/problem/24/D) | Trực tiếp | Hệ phương trình kỳ vọng có self-loop. | 2400 | Chưa làm |  |

<!-- note:23.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:23.2:end -->
<!-- study:23.2:end -->

### 23.3. Bất đẳng thức và thiết kế ngẫu nhiên — C/S/R

- [ ] Union bound để gộp xác suất lỗi qua nhiều so sánh/hash/query.
- [ ] Markov, Chebyshev và Chernoff bounds; điều kiện độc lập cần được kiểm tra cho từng dạng bound.
- [ ] Monte Carlo: giới hạn thời gian nhưng có xác suất sai; Las Vegas: luôn đúng với thời gian ngẫu nhiên.
- [ ] Random permutation, randomized incremental algorithms và backwards analysis.
- [ ] Schwartz–Zippel cho polynomial identity testing trên tập lấy mẫu hữu hạn.
- [ ] Method of conditional expectations để khử ngẫu nhiên khi tính được kỳ vọng có điều kiện.
- [ ] Randomized rounding và randomized contraction — R: hiểu bảo đảm xác suất/xấp xỉ đang được sử dụng.
- [ ] Martingale/optional stopping — R: các điều kiện kỹ thuật là thiết yếu, không chỉ trực giác “trò chơi công bằng”.

<!-- study:23.3:start -->
<a id="practice-23-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-primality_test — Primality Test](https://judge.yosupo.jp/problem/primality_test) | Một nhánh | Minh họa kiểm tra xác suất; dùng base xác định nếu nằm trong miền hỗ trợ. | — | Chưa làm |  |
| 2 | [LC-factorize — Factorize](https://judge.yosupo.jp/problem/factorize) | Một nhánh | Las Vegas: chỉ xuất thừa số đã kiểm chứng, retry khi cần. | — | Chưa làm |  |
| 3 | [LC-sparse_matrix_det — Determinant of Sparse Matrix](https://judge.yosupo.jp/problem/sparse_matrix_det) | Một nhánh | Minh họa đại số ngẫu nhiên; chưa bao phủ martingale/Chernoff. | — | Chưa làm |  |

<!-- note:23.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:23.3:end -->
<!-- study:23.3:end -->

**Tài liệu:** [CF — Sums and Expected Value, phần 1](https://codeforces.com/blog/entry/62690), [phần 2](https://codeforces.com/blog/entry/62792). X1 có sheet `probability` giúp xác định nhu cầu học nhánh này; roadmap giữ nội dung lý thuyết, không chép danh sách đề của sheet.

<a id="k24"></a>

## 24. Chuỗi: tiền tố, khớp mẫu, hashing và palindrome

**Tiên quyết:** 02–03 và tư duy trạng thái ở 10. **Đích hiểu:** phân biệt substring/subsequence, prefix/border và khớp chính xác/khớp xác suất.

### 24.1. Biểu diễn và thuật toán tuyến tính — N/C

- [ ] Alphabet, byte/code point, độ dài và thứ tự từ điển; giả thiết alphabet cố định ảnh hưởng độ phức tạp.
- [ ] Trie, compressed trie/radix trie và lưu cạnh bằng array/map.
- [ ] Prefix function, border chain, failure transition và KMP.
- [ ] Z-function, Z-box invariant và đổi bài khớp mẫu thành xâu ghép với sentinel ngoài alphabet.
- [ ] KMP automaton; xử lý trạng thái đã khớp đầy đủ và tránh nhầm số lần xuất hiện chồng lấn.
- [ ] Period, border và kiểm tra lặp toàn xâu; border không tự động cho chu kỳ chia hết độ dài.
- [ ] Fine–Wilf theorem về hai chu kỳ khi độ dài đủ; kiểm tra đúng điều kiện ngưỡng.
- [ ] Booth/minimal rotation, Duval và liên hệ với Lyndon factorization.

<!-- study:24.1:start -->
<a id="practice-24-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-zalgorithm — Z Algorithm](https://judge.yosupo.jp/problem/zalgorithm) | Trực tiếp | Z-box invariant và đoạn khớp với tiền tố. | — | Chưa làm |  |
| 2 | [CSES-1753 — String Matching](https://cses.fi/problemset/task/1753) | Trực tiếp | KMP/prefix function và matches chồng lấn. | — | Chưa làm |  |
| 3 | [LC-lyndon_factorization — Lyndon Factorization](https://judge.yosupo.jp/problem/lyndon_factorization) | Một nhánh | Nhánh Duval và phân tích Lyndon. | — | Chưa làm |  |

<!-- note:24.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:24.1:end -->
<!-- study:24.1:end -->

### 24.2. Hashing và longest common extension — C/S

- [ ] Polynomial rolling hash, prefix hash, normalization và hash hai chiều.
- [ ] Double hash/random base; tính xác suất lỗi phụ thuộc mô hình lấy mẫu và số phép so sánh.
- [ ] Birthday bound/union bound; không coi modulo lớn là chứng minh không collision.
- [ ] Binary search + hash cho LCP/LCE; suffix array/RMQ là lựa chọn xác định.
- [ ] Dynamic hash bằng Fenwick/segment tree/treap; aggregate phải chứa độ dài để nối đúng.
- [ ] Hash multiset/set bằng đóng góp ngẫu nhiên; XOR triệt tiêu các tần suất chẵn nên cần đúng mô hình.
- [ ] Adversarial anti-hash và chọn phương pháp xác định khi xác suất sai không phù hợp.

<!-- study:24.2:start -->
<a id="practice-24-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1753 — String Matching](https://cses.fi/problemset/task/1753) | Trực tiếp | Giải lại bằng rolling hash và ghi rõ rủi ro collision. | — | Chưa làm |  |
| 2 | [LC-longest_common_substring — Longest Common Substring](https://judge.yosupo.jp/problem/longest_common_substring) | Trực tiếp | Binary search + hash hoặc dùng suffix structure xác định. | — | Chưa làm |  |
| 3 | [CSES-2420 — Palindrome Queries](https://cses.fi/problemset/task/2420) | Trực tiếp | Dynamic forward/reverse hash để kiểm tra palindrome. | — | Chưa làm |  |

<!-- note:24.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:24.2:end -->
<!-- study:24.2:end -->

### 24.3. Palindrome và chuỗi ngắn đặc biệt — C/S

- [ ] Manacher odd/even radius, mirror invariant và đổi radius thành đoạn palindrome.
- [ ] Palindromic Tree/Eertree: mỗi node là một palindrome phân biệt, hai root độ dài −1 và 0.
- [ ] Suffix link của Eertree, số lần xuất hiện và đếm palindrome theo độ dài.
- [ ] Palindromic factorization DP; difference/series links để gom chuyển trạng thái — S.
- [ ] Runs/maximal repetitions — S/R: chu kỳ, độ dài và những cách biểu diễn tuyến tính số lần lặp.
- [ ] String matching với wildcard hoặc khoảng cách Hamming: convolution/bitset là các hướng kết hợp.
- [ ] Edit distance, approximate matching và điều kiện để banded DP tiết kiệm trạng thái.

<!-- study:24.3:start -->
<a id="practice-24-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-enumerate_palindromes — Enumerate Palindromes](https://judge.yosupo.jp/problem/enumerate_palindromes) | Trực tiếp | Manacher odd/even radius. | — | Chưa làm |  |
| 2 | [LC-eertree — Eertree](https://judge.yosupo.jp/problem/eertree) | Trực tiếp | Palindromic tree, suffix links và hai root đặc biệt. | — | Chưa làm |  |
| 3 | [LC-palindromes_in_deque — Palindromes in Deque](https://judge.yosupo.jp/problem/palindromes_in_deque) | Một nhánh | Nhánh palindrome khi thêm/xóa ở hai đầu. | — | Chưa làm |  |

<!-- note:24.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:24.3:end -->
<!-- study:24.3:end -->

**Tài liệu từ Excel:** [VNOI — Hash](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/hash.md), [KMP](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/kmp.md), [CF — A bit more about palindromes](https://codeforces.com/blog/entry/19193). Bổ sung [CP-Algorithms — Lyndon/Duval](https://cp-algorithms.com/string/lyndon_factorization.html), [Manacher](https://cp-algorithms.com/string/manacher.html).

<a id="k25"></a>

## 25. Chuỗi chuyên sâu: automata, suffix structures và nén chỉ mục

**Tiên quyết:** 24, 10 và cây/đồ thị ở 12–14. **Đích hiểu:** mỗi cấu trúc đang gom những substring hay trạng thái tương đương nào.

### 25.1. Aho–Corasick và automaton DP — C/S

- [ ] Trie của nhiều mẫu, failure links và thứ tự BFS để xây automaton.
- [ ] Output links và propagate số lần xuất hiện theo failure tree.
- [ ] Phân biệt chi phí duyệt văn bản với tổng số matches cần xuất ra.
- [ ] Failure tree + Euler order + Fenwick để bật/tắt mẫu trong các mô hình phù hợp.
- [ ] DP đếm/né tập mẫu trên automaton; product với digit/state constraints.
- [ ] Matrix exponentiation trên transition graph khi độ dài chuỗi cần đếm rất lớn.
- [ ] Dynamic dictionary bằng binary decomposition/rebuild — S: không phải thêm node trie rồi giữ nguyên toàn bộ failure links.

<!-- study:25.1:start -->
<a id="practice-25-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1731 — Word Combinations](https://cses.fi/problemset/task/1731) | Bước đệm | Đệm: trie + DP đếm cách tách từ trước nhiều mẫu. | — | Chưa làm |  |
| 2 | [LC-aho_corasick — Aho Corasick](https://judge.yosupo.jp/problem/aho_corasick) | Trực tiếp | Xây failure links và các thông tin automaton của nhiều mẫu. | — | Chưa làm |  |
| 3 | [CF-163E — e-Government](https://codeforces.com/problemset/problem/163/E) | Trực tiếp | Failure tree + Euler/Fenwick để bật/tắt mẫu. | 2800 | Chưa làm |  |

<!-- note:25.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:25.1:end -->
<!-- study:25.1:end -->

### 25.2. Suffix Array và LCP — C/S

- [ ] Rank-doubling, radix/counting sort trong từng vòng và sentinel.
- [ ] Kasai LCP tuyến tính và LCP giữa hai suffix qua RMQ.
- [ ] Pattern interval trong thứ tự suffix; kth substring và đếm substring phân biệt.
- [ ] Generalized suffix array cho nhiều xâu; sentinel riêng và tránh substring vượt biên xâu.
- [ ] Longest common substring qua suffix order và thông tin nguồn của suffix.
- [ ] SA-IS/DC3/skew — S/R: induced sorting hoặc difference cover, điều kiện alphabet và cài đặt.
- [ ] LCP interval tree/Cartesian tree của LCP và quan hệ với suffix tree.

<!-- study:25.2:start -->
<a id="practice-25-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-suffixarray — Suffix Array](https://judge.yosupo.jp/problem/suffixarray) | Trực tiếp | Xây thứ tự suffix và sentinel. | — | Chưa làm |  |
| 2 | [LC-number_of_substrings — Number of Substrings](https://judge.yosupo.jp/problem/number_of_substrings) | Trực tiếp | Đếm substring khác nhau từ SA và LCP. | — | Chưa làm |  |
| 3 | [CSES-2104 — Pattern Positions](https://cses.fi/problemset/task/2104) | Trực tiếp | Pattern interval trong SA và vị trí xuất hiện nhỏ nhất. | — | Chưa làm |  |

<!-- note:25.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:25.2:end -->
<!-- study:25.2:end -->

### 25.3. Suffix Automaton và Suffix Tree — S

- [ ] Endpos equivalence class, `len`, `link`, transition và đoạn độ dài do một state đại diện.
- [ ] Clone state: tách lớp tương đương mà không đại diện cho một lần thêm ký tự mới.
- [ ] Suffix-link tree; propagate occurrence counts theo len giảm dần.
- [ ] Đếm substring, thống kê số lần xuất hiện, kth theo từ điển và ghép nhiều xâu.
- [ ] LCS của hai xâu bằng đi trên SAM và fallback qua suffix link.
- [ ] Generalized SAM: tránh dùng nguyên công thức đếm của xây một xâu nếu cách reset/chèn thay đổi.
- [ ] Suffix tree, edge-label intervals, suffix links và Ukkonen online construction.
- [ ] SA/SAM/suffix tree giải được nhiều yêu cầu giống nhau nhưng trạng thái và trade-off bộ nhớ khác nhau.

<!-- study:25.3:start -->
<a id="practice-25-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-number_of_substrings — Number of Substrings](https://judge.yosupo.jp/problem/number_of_substrings) | Trực tiếp | SAM: tổng len[v]-len[link[v]]. | — | Chưa làm |  |
| 2 | [LC-longest_common_substring — Longest Common Substring](https://judge.yosupo.jp/problem/longest_common_substring) | Trực tiếp | Đi trên SAM và fallback qua suffix link. | — | Chưa làm |  |
| 3 | [CSES-2109 — Substring Order II](https://cses.fi/problemset/task/2109) | Trực tiếp | Kth substring có xét số lần xuất hiện; propagate occurrence counts. | — | Chưa làm |  |

<!-- note:25.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:25.3:end -->
<!-- study:25.3:end -->

### 25.4. Automata và chỉ mục nén — S/R

- [ ] DFA/NFA, product automaton, subset construction và state minimization.
- [ ] Myhill–Nerode như cách nhìn các prefix có cùng tập hậu tố chấp nhận được — R.
- [ ] Burrows–Wheeler transform, LF mapping và inverse transform.
- [ ] FM-index: backward search dựa trên rank; succinct rank/select là kiến thức phụ trợ.
- [ ] Grammar compression, straight-line programs và string equality trên biểu diễn nén — R.
- [ ] Persistent text/rope, hashing trên sequence tree và phần nào có thể xử lý online thực sự.

<!-- study:25.4:start -->
<a id="practice-25-4"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-suffixarray — Suffix Array](https://judge.yosupo.jp/problem/suffixarray) | Bước đệm | Đệm: thứ tự suffix trước khi học BWT/LF mapping. | — | Chưa làm |  |
| 2 | [LC-static_range_frequency — Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) | Bước đệm | Đệm: rank/frequency trên prefix, thao tác nền của compressed index. | — | Chưa làm |  |
| 3 | [LC-number_of_substrings — Number of Substrings](https://judge.yosupo.jp/problem/number_of_substrings) | Bước đệm | Đệm về chỉ mục substring; ba bài này chưa yêu cầu cài FM-index. | — | Chưa làm |  |

<!-- note:25.4:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:25.4:end -->
<!-- study:25.4:end -->

**Tài liệu:** [VNOI — Aho–Corasick](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/aho-corasick.md), [Suffix Array](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/suffix-array.md), [Suffix Automaton](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/suffix-automaton.md), từ X2 `Danh sách Thuật toán!85–87`; [CP-Algorithms — SAM](https://cp-algorithms.com/string/suffix-automaton.html) bổ sung định nghĩa và các tính chất.

<a id="k26"></a>

## 26. Hình học phẳng, hình học nguyên và đường quét

**Tiên quyết:** 01–03, kiểu số đủ rộng và cấu trúc truy vấn. **Đích hiểu:** tách geometric predicate khỏi phép dựng tọa độ, xử lý nhất quán những trường hợp suy biến.

### 26.1. Các primitive 2D — N/C

- [ ] Vector, dot/cross, orientation và signed area.
- [ ] Point-on-segment, segment intersection gồm endpoint/overlap/collinear.
- [ ] Line/ray/segment; projection, reflection và khoảng cách điểm–đường/đoạn.
- [ ] Line intersection bằng tham số hoặc determinant; xử lý song song và trùng đường.
- [ ] Circle-line/circle-circle intersection; tiếp tuyến chung và tiếp xúc.
- [ ] Polar sort: half-plane trước, cross sau; comparator phải nhất quán với vector 0 và điểm trùng.
- [ ] Integer predicates cho tính đúng đắn; số thực cho tọa độ dựng khi cần.
- [ ] Tolerance theo thang tọa độ; tránh vừa dùng epsilon sort vừa giả định quan hệ thứ tự chính xác.

<!-- study:26.1:start -->
<a id="practice-26-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-2189 — Point Location Test](https://cses.fi/problemset/task/2189) | Trực tiếp | Orientation bằng cross product chính xác. | — | Chưa làm |  |
| 2 | [CSES-2190 — Line Segment Intersection](https://cses.fi/problemset/task/2190) | Trực tiếp | Intersection với endpoint, overlap và collinear. | — | Chưa làm |  |
| 3 | [LC-sort_points_by_argument — Sort Points by Argument](https://judge.yosupo.jp/problem/sort_points_by_argument) | Trực tiếp | Polar sort bằng half-plane và strict weak ordering. | — | Chưa làm |  |

<!-- note:26.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:26.1:end -->
<!-- study:26.1:end -->

### 26.2. Polygon, convexity và lattice — C/S

- [ ] Shoelace, diện tích có hướng và thứ tự CW/CCW.
- [ ] Point in polygon bằng ray casting hoặc winding number; quy ước điểm trên biên.
- [ ] Point in convex polygon O(log N) với định hướng và điểm neo đúng.
- [ ] Convex hull bằng monotone chain/Graham; chính sách giữ điểm thẳng hàng.
- [ ] Rotating calipers: diameter, minimum width, antipodal pairs và diện tích hộp bao.
- [ ] Minkowski sum của hai polygon lồi theo thứ tự góc cạnh; chuẩn hóa điểm bắt đầu.
- [ ] Pick theorem cho lattice polygon đơn; boundary lattice points bằng gcd của độ lệch tọa độ.
- [ ] Convex polygon clipping và giao các miền lồi.
- [ ] Triangle centers/barycentric coordinates — S: lựa chọn biểu diễn theo phép dựng.

<!-- study:26.2:start -->
<a id="practice-26-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-static_convex_hull — Static Convex Hull](https://judge.yosupo.jp/problem/static_convex_hull) | Trực tiếp | Monotone chain và chính sách xử lý điểm thẳng hàng. | — | Chưa làm |  |
| 2 | [LC-furthest_pair — Furthest Pair of Points](https://judge.yosupo.jp/problem/furthest_pair) | Trực tiếp | Convex hull + rotating calipers. | — | Chưa làm |  |
| 3 | [CSES-2193 — Polygon Lattice Points](https://cses.fi/problemset/task/2193) | Trực tiếp | Pick theorem và số lattice points trên biên bằng gcd. | — | Chưa làm |  |

<!-- note:26.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:26.2:end -->
<!-- study:26.2:end -->

### 26.3. Sweep line và metric transformations — C/S

- [ ] Events + active set; thứ tự insert/query/remove quyết định tính bao gồm biên.
- [ ] Segment union length và rectangle union area bằng segment tree trên độ phủ.
- [ ] Rectangle union perimeter cần thông tin số component phủ và biên trái/phải.
- [ ] Counting intersections theo trục bằng sweep + Fenwick.
- [ ] Closest pair bằng divide-and-conquer hoặc sweep; khác với xây hull rồi tìm đường kính.
- [ ] Manhattan transform `u=x+y, v=x−y`; chú ý parity và khôi phục tọa độ.
- [ ] Manhattan MST bằng các phép quay/đổi dấu và tập ứng viên có chứng minh.
- [ ] Circular sweep, angular intervals và xử lý khoảng vượt 2π.
- [ ] Arrangement của segment và Bentley–Ottmann — R: giao điểm trùng, event ordering và robustness.

<!-- study:26.3:start -->
<a id="practice-26-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-area_of_union_of_rectangles — Area of Union of Rectangles](https://judge.yosupo.jp/problem/area_of_union_of_rectangles) | Trực tiếp | Sweep line + segment tree độ phủ, giữ độ dài thật khi nén. | — | Chưa làm |  |
| 2 | [LC-closest_pair — Closest Pair of Points](https://judge.yosupo.jp/problem/closest_pair) | Trực tiếp | Closest pair bằng chia để trị hoặc đường quét. | — | Chưa làm |  |
| 3 | [LC-manhattanmst — Manhattan MST](https://judge.yosupo.jp/problem/manhattanmst) | Trực tiếp | Biến đổi tọa độ và tạo tập cạnh ứng viên có chứng minh. | — | Chưa làm |  |

<!-- note:26.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:26.3:end -->
<!-- study:26.3:end -->

**Tài liệu:** [VNOI — Geometry cơ bản](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/geometry/basic-geometry-2.md), [Convex Hull](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/translate/wcipeg/Convex-Hull.md); X2 có [MarisaOJ — Sweep Line](https://marisaoj.com/module/74). Bổ sung [CP-Algorithms — Minkowski Sum](https://cp-algorithms.com/geometry/minkowski.html).

<a id="k27"></a>

## 27. Hình học chuyên sâu, tối ưu liên tục và cấu trúc không gian

**Tiên quyết:** 26; 23 cho randomized incremental analysis. **Đích hiểu:** nhận ra khi một thuật toán phụ thuộc dimension cố định, tính lồi hoặc vị trí tổng quát.

### 27.1. Nửa mặt phẳng, Voronoi và hình học lồi — S/R

- [ ] Half-plane intersection bằng sort góc + deque, xử lý nửa mặt phẳng song song.
- [ ] Miền rỗng, không bị chặn, chỉ còn đoạn/điểm; không mặc định kết quả là polygon có diện tích dương.
- [ ] Minimum enclosing circle bằng randomized incremental algorithm; boundary set có tối đa ba điểm trong 2D.
- [ ] Voronoi cells, Delaunay dual và empty circumcircle property.
- [ ] Fortune sweep/divide-and-conquer/incremental Delaunay — R: ba hướng dựng khác nhau với robustness riêng.
- [ ] Geometric duality giữa điểm và đường; diễn giải truy vấn extreme point qua hull trong không gian đối ngẫu.
- [ ] Support function, rotating calipers và Minkowski sum như các cách nhìn cùng cấu trúc lồi.
- [ ] Dynamic convex hull — S/R: insert-only, offline và fully dynamic có độ khó khác nhau.

<!-- study:27.1:start -->
<a id="practice-27-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-minimum_enclosing_circle — Minimum Enclosing Circle](https://judge.yosupo.jp/problem/minimum_enclosing_circle) | Một nhánh | Nhánh randomized incremental enclosing circle. | — | Chưa làm |  |
| 2 | [LG-P4196 — Half-plane Intersection / Convex Polygons](https://www.luogu.com.cn/problem/P4196) | Một nhánh | Nhánh half-plane intersection của các miền lồi. | — | Chưa làm |  |
| 3 | [LC-euclidean_mst — Euclidean MST](https://judge.yosupo.jp/problem/euclidean_mst) | Một nhánh | Nhánh Delaunay để lấy tập cạnh ứng viên cho Euclidean MST. | — | Chưa làm |  |

<!-- note:27.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:27.1:end -->
<!-- study:27.1:end -->

### 27.2. 3D và hình học tính toán số — S/R

- [ ] Cross product 3D, scalar triple product và thể tích có hướng.
- [ ] Line-plane/plane-plane intersection và kiểm tra đồng phẳng.
- [ ] 3D convex hull; coplanar points, orientation và dựng mặt nhất quán.
- [ ] Polyhedron volume bằng tetrahedralization có hướng.
- [ ] Great-circle/spherical distance — R: miền của acos và độ ổn định khi góc nhỏ.
- [ ] Low-dimensional linear programming/Seidel — R: randomization và số ràng buộc biên nhỏ.
- [ ] KD-tree, range search và nearest neighbor; curse of dimensionality và input đối kháng.
- [ ] Adaptive predicates/exact arithmetic — R: vì sao tăng epsilon không sửa được mọi lỗi topology.

<!-- study:27.2:start -->
<a id="practice-27-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-static_convex_hull — Static Convex Hull](https://judge.yosupo.jp/problem/static_convex_hull) | Bước đệm | Đệm 2D: orientation và tổ chức biên hull trước không gian 3D. | — | Chưa làm |  |
| 2 | [LG-P4724 — 3D Convex Hull](https://www.luogu.com.cn/problem/P4724) | Trực tiếp | 3D convex hull và diện tích mặt; xử lý đồng phẳng/suy biến. | — | Chưa làm |  |
| 3 | [LC-closest_pair — Closest Pair of Points](https://judge.yosupo.jp/problem/closest_pair) | Một nhánh | Nhánh tìm kiếm hình học chính xác; vẫn là dữ liệu 2D của đề. | — | Chưa làm |  |

<!-- note:27.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:27.2:end -->
<!-- study:27.2:end -->

### 27.3. Phương pháp số và tối ưu — C/S/R

- [ ] Bisection tìm nghiệm khi có bracket phù hợp; khác tối ưu hàm đơn đỉnh bằng ternary search.
- [ ] Newton–Raphson: đạo hàm, điểm khởi tạo, hội tụ cục bộ và trường hợp bước nhảy không ổn định.
- [ ] Numerical integration bằng Simpson/adaptive Simpson; điều kiện trơn và ước lượng sai số.
- [ ] Golden-section search cho tối ưu một chiều; không thay điều kiện unimodal bằng quan sát vài mẫu.
- [ ] Convex optimization cơ bản: gradient, subgradient và điều kiện tối ưu.
- [ ] Simulated annealing/local search — R: heuristic, cần phân biệt chất lượng thực nghiệm với chứng minh tối ưu.
- [ ] Tối ưu hàm nhiều cực trị không được bảo đảm chỉ bằng ternary search lồng nhau.

<!-- study:27.3:start -->
<a id="practice-27-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-780B — The Meeting Place Cannot Be Changed](https://codeforces.com/problemset/problem/780/B) | Trực tiếp | Hàm một chiều lồi và kiểm soát sai số tối ưu. | 1600 | Chưa làm |  |
| 2 | [CF-1730B — Meeting on the Line](https://codeforces.com/problemset/problem/1730/B) | Trực tiếp | So sánh tối ưu số với suy ra công thức chính xác. | 1600 | Chưa làm |  |
| 3 | [LG-P4525 — Adaptive Simpson Integration 1](https://www.luogu.com.cn/problem/P4525) | Một nhánh | Nhánh adaptive Simpson và điều kiện dừng theo sai số. | — | Chưa làm |  |

<!-- note:27.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:27.3:end -->
<!-- study:27.3:end -->

**Tài liệu:** [CP-Algorithms — Half-plane Intersection](https://cp-algorithms.com/geometry/halfplane-intersection.html), [Delaunay/Voronoi](https://cp-algorithms.com/geometry/delaunay.html), [Minimum Enclosing Circle](https://cp-algorithms.com/geometry/enclosing-circle.html). Đây là phần mở rộng ngoài những mục hình học căn bản trong Excel.

<a id="k28"></a>

## 28. Lý thuyết trò chơi, minimax và cấu trúc chiến lược

**Tiên quyết:** 01, 10, 12 và thao tác bit. **Đích hiểu:** xác định loại trò chơi và điều kiện kết thúc trước khi chọn Nim/Grundy hay minimax.

### 28.1. Trạng thái thắng/thua và Nim — N/C

- [ ] Normal play/misère, impartial/partizan, perfect information và zero-sum.
- [ ] Winning/losing states trên DAG trạng thái; trạng thái không có nước đi và luật thắng.
- [ ] Minimax DP, score difference và optimal play khi hai người có mục tiêu đối kháng.
- [ ] Strategy stealing chỉ chứng minh tồn tại chiến lược trong những giả thiết cụ thể, không tự dựng nước đi.
- [ ] Nim-sum, chứng minh XOR=0 là trạng thái thua cho Nim thường.
- [ ] Misère Nim và trường hợp toàn bộ heap có kích thước 1.
- [ ] Subtraction games: DP, tính tuần hoàn nếu chứng minh được và giới hạn cửa sổ trạng thái.

<!-- study:28.1:start -->
<a id="practice-28-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1097 — Removal Game](https://cses.fi/problemset/task/1097) | Trực tiếp | Minimax bằng score difference trên đoạn. | — | Chưa làm |  |
| 2 | [CSES-1098 — Nim Game II](https://cses.fi/problemset/task/1098) | Trực tiếp | Nim thường và chứng minh Nim-sum. | — | Chưa làm |  |
| 3 | [CSES-1099 — Stair Game](https://cses.fi/problemset/task/1099) | Trực tiếp | Misere Nim: xét riêng các đống toàn kích thước 1. | — | Chưa làm |  |

<!-- note:28.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:28.1:end -->
<!-- study:28.1:end -->

### 28.2. Sprague–Grundy và trò chơi tổng — C/S

- [ ] Grundy bằng mex của các trạng thái kế tiếp trên game vô tư, hữu hạn, không chu trình.
- [ ] Disjunctive sum của các game độc lập; người chơi chọn đúng một component mỗi lượt.
- [ ] XOR Grundy chỉ dùng cho đúng phép tổng và normal play nêu trên.
- [ ] Tách một cấu hình thành các game độc lập; cần kiểm tra thao tác không còn tương tác giữa component.
- [ ] Green Hackenbush, rooted tree games và phép biến đổi Grundy chuyên biệt — S.
- [ ] Misère quotients — R: không thay công thức Grundy thường bằng một chỉnh sửa tùy ý.
- [ ] Wythoff Nim/Beatty sequences — S: chiến lược dựa trên cấu trúc số học khác XOR heap thông thường.

<!-- study:28.2:start -->
<a id="practice-28-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-2207 — Grundy's Game](https://cses.fi/problemset/task/2207) | Trực tiếp | Mex và Grundy cho game tách heap. | — | Chưa làm |  |
| 2 | [CF-15C — Industrial Nim](https://codeforces.com/problemset/problem/15/C) | Trực tiếp | Biến đổi cấu hình thành XOR của những heap tương đương. | 2000 | Chưa làm |  |
| 3 | [CF-768E — Game of Stones](https://codeforces.com/problemset/problem/768/E) | Trực tiếp | Xác định trạng thái Grundy trước khi XOR các game độc lập. | 2100 | Chưa làm |  |

<!-- note:28.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:28.2:end -->
<!-- study:28.2:end -->

### 28.3. Chu trình, hòa và game search — C/S/R

- [ ] Game trên đồ thị có chu trình: retrograde analysis từ trạng thái kết thúc để phân loại thắng/thua/hòa.
- [ ] Trạng thái chưa được gán thắng/thua có thể là hòa trong mô hình infinite play là hòa, không nhất thiết Grundy chưa tính xong.
- [ ] Attractor sets, reachability games và safety games — S/R.
- [ ] Alpha–beta pruning cho minimax tree; thứ tự xét nước đi ảnh hưởng tốc độ nhưng không đổi đáp án.
- [ ] Transposition table, symmetry reduction và Zobrist hashing cho game search.
- [ ] Mixed strategies và minimax theorem cho matrix games — R; khác trò chơi luân phiên có thông tin hoàn hảo.

<!-- study:28.3:start -->
<a id="practice-28-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1729 — Stick Game](https://cses.fi/problemset/task/1729) | Bước đệm | Đệm: win/lose trên DAG trạng thái hữu hạn. | — | Chưa làm |  |
| 2 | [CF-936B — Sleepy Game](https://codeforces.com/problemset/problem/936/B) | Trực tiếp | Game graph có chu trình; phân biệt win/lose/draw và dựng đường đi. | 2100 | Chưa làm |  |
| 3 | [CF-1382B — Sequential Nim](https://codeforces.com/problemset/problem/1382/B) | Một nhánh | Nhánh game tuần tự có chiến lược; chưa phải bài cài alpha-beta/MCTS. | 1100 | Chưa làm |  |

<!-- note:28.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:28.3:end -->
<!-- study:28.3:end -->

**Tài liệu:** [CP-Algorithms — Sprague–Grundy/Nim](https://cp-algorithms.com/game_theory/sprague-grundy-nim.html), [Games on arbitrary graphs](https://cp-algorithms.com/game_theory/games_on_graphs.html). Các sheet `Adhoc-Game, String` của X1 và `Khác` của X2 là đầu mối phân nhóm ban đầu.

<a id="k29"></a>

## 29. Ngẫu nhiên hóa, tham số nhỏ và thuật toán mũ có kiểm soát

**Tiên quyết:** 01, 10, 12, 23. **Đích hiểu:** chứng minh được phần nào bị chặn bởi tham số nhỏ và phần nào chỉ chạy nhanh theo kỳ vọng.

### 29.1. Không gian mũ nhưng có cấu trúc — C/S

- [ ] Meet-in-the-middle theo phần tử, theo đường đi hoặc theo các biến độc lập.
- [ ] Branch-and-bound: lower/upper bound phải hợp lệ mới được cắt nhánh chính xác.
- [ ] IDDFS/IDA*: admissible heuristic và đổi bộ nhớ lấy số lần mở rộng lại.
- [ ] A* trên đồ thị trạng thái; consistency và điều kiện không cần mở lại node.
- [ ] Exact cover/Algorithm X/Dancing Links — S: hiệu quả nhờ cấu trúc sparse, không có bảo đảm đa thức chung.
- [ ] Maximum clique/independent set bằng branching, coloring bound và bitset.
- [ ] Subset DP, inclusion–exclusion exponential algorithms và lựa chọn giữa 2^N/3^N/N!.
- [ ] Symmetry breaking, canonical ordering và tránh duyệt nhiều biểu diễn của cùng đối tượng.

<!-- study:29.1:start -->
<a id="practice-29-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CSES-1628 — Meet in the Middle](https://cses.fi/problemset/task/1628) | Trực tiếp | MITM để giảm số trạng thái mũ. | — | Chưa làm |  |
| 2 | [LC-maximum_independent_set — Maximum Independent Set](https://judge.yosupo.jp/problem/maximum_independent_set) | Trực tiếp | Branch-and-bound/bitset hoặc MITM tùy giới hạn. | — | Chưa làm |  |
| 3 | [LC-chromatic_number — Chromatic Number](https://judge.yosupo.jp/problem/chromatic_number) | Trực tiếp | Thuật toán exact exponential theo số đỉnh. | — | Chưa làm |  |

<!-- note:29.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:29.1:end -->
<!-- study:29.1:end -->

### 29.2. Parameterized algorithms — S/R

- [ ] Fixed-parameter tractability: f(k)·poly(N) khác N^k (XP).
- [ ] Bounded search tree, kernelization và reduction rules giữ tương đương nghiệm.
- [ ] Vertex cover parameter k, feedback vertex set và những tham số cấu trúc khác — S/R.
- [ ] DP theo treewidth/pathwidth; state chỉ ghi thông tin trên boundary/bag.
- [ ] Rank-based state compression và representative sets — R.
- [ ] Color coding, xác suất phủ đủ màu và số lần lặp cần thiết.
- [ ] Important separators, iterative compression — R: mở rộng sau khi hiểu bài toán quyết định và witness.
- [ ] Khi miền giá trị nhỏ, alphabet nhỏ, số giá trị khác nhau nhỏ hoặc độ rộng nhỏ: đổi tham số thay vì chỉ nhìn N.

<!-- study:29.2:start -->
<a id="practice-29-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-maximum_independent_set — Maximum Independent Set](https://judge.yosupo.jp/problem/maximum_independent_set) | Bước đệm | Đệm về tham số N nhỏ; không đồng nhất với FPT theo kích thước nghiệm. | — | Chưa làm |  |
| 2 | [LC-minimum_steiner_tree — Minimum Steiner Tree](https://judge.yosupo.jp/problem/minimum_steiner_tree) | Trực tiếp | Subset DP theo số terminal, khai thác tham số nhỏ. | — | Chưa làm |  |
| 3 | [LC-tree_decomposition_width_2 — Tree Decomposition (Width 2)](https://judge.yosupo.jp/problem/tree_decomposition_width_2) | Một nhánh | Nhánh cấu trúc: nhận diện/dựng decomposition độ rộng 2, trước DP theo treewidth. | — | Chưa làm |  |

<!-- note:29.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:29.2:end -->
<!-- study:29.2:end -->

### 29.3. Randomization và heuristic — C/S/R

- [ ] Random sampling để lấy ứng viên, sau đó kiểm chứng chính xác nếu có thể.
- [ ] Randomized incremental geometry, treap và quickselect: những mô hình kỳ vọng khác nhau.
- [ ] Polynomial identity testing và randomized determinant/rank; dùng bound xác suất thay vì khẳng định tuyệt đối.
- [ ] Zobrist/set hashing: chứng minh tính chất cần dùng và cộng xác suất lỗi qua toàn bộ thao tác.
- [ ] Random contraction cho min-cut; điều kiện mỗi lần thử độc lập.
- [ ] Simulated annealing, hill climbing, beam search và MCTS — R: thuật toán tìm kiếm thực nghiệm, không mặc định tối ưu.
- [ ] Reproducible seed, đa seed và adversarial input như công cụ đánh giá thiết kế ngẫu nhiên.

<!-- study:29.3:start -->
<a id="practice-29-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [LC-factorize — Factorize](https://judge.yosupo.jp/problem/factorize) | Trực tiếp | Randomized factorization có kiểm chứng và retry. | — | Chưa làm |  |
| 2 | [LC-minimum_enclosing_circle — Minimum Enclosing Circle](https://judge.yosupo.jp/problem/minimum_enclosing_circle) | Trực tiếp | Randomized incremental algorithm và backwards analysis. | — | Chưa làm |  |
| 3 | [LC-sparse_matrix_det — Determinant of Sparse Matrix](https://judge.yosupo.jp/problem/sparse_matrix_det) | Một nhánh | Nhánh randomized linear algebra với xác suất lỗi được kiểm soát. | — | Chưa làm |  |

<!-- note:29.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:29.3:end -->
<!-- study:29.3:end -->

**Tài liệu:** các tutorial gốc về randomization, bitset và các kỹ thuật nhỏ được dẫn trong [CF — Tổng mục blog](https://codeforces.com/blog/entry/91363); [CF — Collection of little techniques](https://codeforces.com/blog/entry/100910) là nguồn có trong X1. Parameterized complexity là nhánh mở rộng biên soạn thêm, nên học theo một chuyên đề thay vì ghi nhớ tên rời rạc.

<a id="k30"></a>

## 30. Mô hình hóa, constructive, interactive và các kỹ thuật kết hợp

**Tiên quyết:** 01–04 và các nhánh liên quan. **Đích hiểu:** tìm được cách biểu diễn khiến những công cụ đã học trở nên áp dụng được.

### 30.1. Thay đổi góc nhìn — N/C/S

- [ ] Đếm phần bù, đếm đóng góp từng phần tử và đổi thứ tự tổng.
- [ ] Đổi từ trạng thái cuối sang thao tác đảo; kiểm tra phép đảo có giữ đầy đủ thông tin.
- [ ] Tách theo giá trị cuối/nhỏ nhất/lớn nhất, theo vị trí chia hoặc theo một đối tượng được đánh dấu.
- [ ] Gom trạng thái theo equivalence class, quotient graph và canonical representative.
- [ ] Biến đổi affine, đổi hệ tọa độ, prefix/suffix và chuyển ràng buộc thành dominance.
- [ ] Parametric search, feasibility oracle và lời giải quyết định trước lời giải tối ưu.
- [ ] Lưu đủ thống kê để “đóng” dưới phép hợp thành; monoid/matrix là ngôn ngữ thiết kế, không chỉ một template.
- [ ] Chu trình hoán vị, inversion parity, permutation matrix và các thao tác sinh nhóm.
- [ ] Tách hạng độc lập với query/transition; precompute chỉ phần có khả năng tái sử dụng.

<!-- study:30.1:start -->
<a id="practice-30-1"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-1398C — Good Subarrays](https://codeforces.com/problemset/problem/1398/C) | Trực tiếp | Đổi biểu diễn để ràng buộc đoạn trở thành cặp prefix. | 1600 | Chưa làm |  |
| 2 | [CF-786B — Legacy](https://codeforces.com/problemset/problem/786/B) | Trực tiếp | Đổi mô hình đồ thị bằng node đại diện cho đoạn. | 2300 | Chưa làm |  |
| 3 | [CF-1082G — Petya and Graph](https://codeforces.com/problemset/problem/1082/G) | Trực tiếp | Đổi bài chọn tập thành maximum closure/min-cut. | 2400 | Chưa làm |  |

<!-- note:30.1:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:30.1:end -->
<!-- study:30.1:end -->

### 30.2. Constructive và bất biến — C/S

- [ ] Điều kiện cần từ parity, gcd, tổng, degree, diện tích hoặc số component.
- [ ] Chứng minh điều kiện đủ bằng quy trình dựng, không chỉ tìm cấu hình đúng trên vài ví dụ.
- [ ] Greedy có sửa, quy nạp theo kích thước, dùng gadget nhỏ rồi ghép.
- [ ] Extremal construction: đạt đúng cận dưới/cận trên đã chứng minh.
- [ ] Dựng permutation theo block/cycle, graph theo degree và matrix theo rank/marginal sums.
- [ ] Local moves và connectivity của tập cấu hình; điều kiện nào bất biến dưới mọi phép đổi.
- [ ] Certificate/witness: kiểm tra đầu ra tuyến tính nếu có thể, kể cả khi thuật toán dựng phức tạp.

<!-- study:30.2:start -->
<a id="practice-30-2"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-1355D — Game With Array](https://codeforces.com/problemset/problem/1355/D) | Trực tiếp | Tìm invariant và dựng một cấu hình chứng nhận điều kiện đủ. | 1400 | Chưa làm |  |
| 2 | [CF-1470D — Strange Housing](https://codeforces.com/problemset/problem/1470/D) | Trực tiếp | Dựng tập đỉnh theo cấu trúc đồ thị và chứng minh hợp lệ. | 2200 | Chưa làm |  |
| 3 | [CF-388B — Fox and Minimal path](https://codeforces.com/problemset/problem/388/B) | Trực tiếp | Gadget đồ thị để mã hóa số đường đi mong muốn. | 1900 | Chưa làm |  |

<!-- note:30.2:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:30.2:end -->
<!-- study:30.2:end -->

### 30.3. Interactive và communication — C/S/R

- [ ] Query model, thông tin nhận được, giới hạn query và cách tính chi phí thao tác.
- [ ] Information-theoretic lower bound: số transcript cần để phân biệt những cấu hình có thể.
- [ ] Binary splitting, ternary comparisons và group testing theo đúng loại oracle.
- [ ] Adversarial judge, adaptive strategy và câu hỏi phải giữ invariant sau mọi câu trả lời hợp lệ.
- [ ] Noisy responses, majority amplification và điều kiện độc lập của lỗi — S/R.
- [ ] Protocol: flush, đọc trạng thái lỗi, dừng đúng lúc và tách query khỏi output cuối.
- [ ] Reconstruction từ subset sums/distances/comparisons; chọn tập câu hỏi có đủ khả năng nhận dạng.
- [ ] Communication complexity/coding ideas — R: trao đổi ít bit, mã hóa thông tin và giới hạn phân biệt.

<!-- study:30.3:start -->
<a id="practice-30-3"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-679A — Bear and Prime 100](https://codeforces.com/problemset/problem/679/A) | Trực tiếp | Interactive nhận dạng với số query nhỏ; protocol và flush. | 1400 | Chưa làm |  |
| 2 | [CF-1520F1 — Guess the K-th Zero (Easy version)](https://codeforces.com/problemset/problem/1520/F1) | Trực tiếp | Interactive binary search với oracle tổng đoạn. | 1600 | Chưa làm |  |
| 3 | [CF-1407C — Chocolate Bunny](https://codeforces.com/problemset/problem/1407/C) | Trực tiếp | So sánh qua hai query modulo để dựng hoán vị. | 1600 | Chưa làm |  |

<!-- note:30.3:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:30.3:end -->
<!-- study:30.3:end -->

### 30.4. Các phép kết hợp đáng chủ động nhận diện — C/S

- [ ] Euler order + Fenwick/segment tree cho subtree; HLD + aggregate hai chiều cho path.
- [ ] Reconstruction tree + LCA + range query cho connectivity theo ngưỡng.
- [ ] Segment tree theo thời gian + rollback DSU/basis cho thao tác có thời gian sống.
- [ ] CDQ + Fenwick cho dominance; CDQ + convolution cho một số truy hồi online.
- [ ] Centroid + counting/sorting/convolution cho đường đi qua tâm.
- [ ] DP + automaton + matrix exponentiation cho chuỗi dài có ràng buộc mẫu.
- [ ] Tree DP + polynomial convolution cho phân bố theo kích thước/số nhóm.
- [ ] Matching/flow + binary search để tối ưu bottleneck khi feasibility đơn điệu.
- [ ] Virtual tree + DP cho tập đỉnh nhỏ trong cây lớn.
- [ ] Möbius inversion + floor-quotient grouping cho tổng theo gcd/ước.
- [ ] Convexity/Monge + DP, hoặc Lagrangian + data structure, khi có chứng minh cấu trúc tương ứng.

<!-- study:30.4:start -->
<a id="practice-30-4"></a>

**Áp dụng — 3 bài mẫu**

| Bài | Đề bài | Vai trò | Trọng tâm áp dụng | CF rating | Trạng thái | Ghi chú của mình |
| :---: | :--- | :--- | :--- | :---: | :--- | :--- |
| 1 | [CF-600E — Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | Trực tiếp | Tree traversal + small-to-large/sack + bộ đếm tần suất. | 2300 | Chưa làm |  |
| 2 | [CF-1416D — Graph and Queries](https://codeforces.com/problemset/problem/1416/D) | Trực tiếp | Xử lý ngược + reconstruction tree + subtree segment tree. | 2600 | Chưa làm |  |
| 3 | [LC-frequency_table_of_tree_distance — Frequency Table of Tree Distance](https://judge.yosupo.jp/problem/frequency_table_of_tree_distance) | Trực tiếp | Centroid decomposition + polynomial convolution. | — | Chưa làm |  |

<!-- note:30.4:start -->
**Ghi chú khi học**

| Mục cần ghi | Ghi chú của mình |
| :--- | :--- |
| Ý chính tự diễn giải | |
| Điều kiện áp dụng / độ phức tạp | |
| Lỗi / phản ví dụ | |
| Câu hỏi chưa rõ | |
| Ngày ôn lại | |
<!-- note:30.4:end -->
<!-- study:30.4:end -->

**Tài liệu:** [CF — Collection of little techniques](https://codeforces.com/blog/entry/100910), [CF — Non-trivial DP Tricks](https://codeforces.com/blog/entry/47764), [CF — Reachability Tree](https://codeforces.com/blog/entry/85714). Những phép kết hợp trên là bản đồ tổng hợp, không hàm ý mọi bài thuộc một nhóm đều dùng được cùng công thức.

<a id="dependencies"></a>

## Các chuỗi tiên quyết nên nhớ

| Nhánh muốn đạt | Chuỗi kiến thức nên nắm |
| :--- | :--- |
| Segment Tree Beats | Monoid → segment tree → lazy composition → extrema metadata → khấu hao/potential |
| Persistent order statistics | Nén tọa độ → frequency segment tree → path copying → hiệu hai phiên bản |
| Offline dynamic connectivity | DSU → union by size → rollback → khoảng sống cạnh → segment tree theo thời gian |
| Mo trên cây có update | Euler hai lần + LCA → toggle path → Mo L/R → apply/undo theo thời gian |
| Kruskal Reconstruction Tree | DSU + Kruskal → node hợp nhất → LCA/ancestor theo ngưỡng → subtree query |
| Dynamic tree DP | Tree DP → monoid/ma trận chuyển → HLD → segment tree; topology động thêm LCT/Top Tree thích hợp |
| CHT/Li Chao | Biến đổi DP → họ đường thẳng → thứ tự slope/x → chọn hull hoặc Li Chao |
| Monge/SMAWK | Partition DP → cost matrix → quadrangle/Monge → monotone opt → totally monotone search |
| Slope Trick | Hàm lồi từng đoạn → slope/breakpoints → phép biến đổi hàm → heap và lazy offset |
| Aliens/WQS | Tối ưu có ràng buộc số nhóm → Lagrangian → count theo λ → phá hòa và khôi phục |
| FPS log/exp | Trường modulo → NTT → series inverse → Newton doubling → derivative/integral → log/exp |
| Bostan–Mori | Linear recurrence → rational GF → polynomial convolution → hệ số xa của P/Q |
| Đếm không giao nhau bằng determinant | Đếm đường trên DAG → determinant → dấu hoán vị → điều kiện áp dụng LGV |
| Matching tổng quát | Augmenting path → bipartite matching → odd cycle obstruction → blossom contraction |
| Automaton counting | Trie/KMP → automaton → DP trên product states → matrix/recurrence |
| Compressed string index | Suffix order → rank/select → BWT/LF mapping → FM-index |
| Hình học nâng cao | Exact orientation → polygon/hull → convexity → half-planes/duality → Voronoi/Delaunay |

<a id="distinctions"></a>

## Các cặp khái niệm dễ nhầm

| Cặp khái niệm | Điểm cần phân biệt |
| :--- | :--- |
| Worst-case / amortized / expected | Theo một thao tác xấu nhất / cả chuỗi thao tác / nguồn ngẫu nhiên xác định |
| Sparse table / disjoint sparse table | Truy vấn chồng lấn cần idempotence / tách đoạn để chỉ cần associativity |
| DSU / sack / reconstruction tree | Quản lý component / gộp dữ liệu subtree / lưu lịch sử hợp nhất thành cây |
| Persistence / rollback | Giữ nhiều phiên bản có thể truy cập / quay lại trạng thái qua lịch sử hoàn tác |
| Tree center / centroid | Tối ưu khoảng cách xa nhất / cân bằng kích thước sau khi cắt |
| Euler entry order / Euler walk / Euler hai lần | Subtree interval / LCA-RMQ / toggle node trong Mo path |
| Bridge tree / block-cut tree | Co theo 2-edge connectivity / biểu diễn khối song liên thông đỉnh và đỉnh khớp |
| D&C DP / Knuth / SMAWK | Opt theo endpoint từng lớp / opt hai biên interval / tìm minima totally monotone matrix |
| CHT / Slope Trick | Chọn đường tốt trong một họ / duy trì một hàm lồi và các phép biến đổi của nó |
| WQS / binary search thông thường | Tối ưu hàm có penalty và khôi phục cardinality / tìm điểm chuyển của predicate |
| MST / shortest-path tree | Tối thiểu tổng cạnh nối mọi đỉnh / tối ưu khoảng cách từ nguồn |
| Flow / matching / stable matching | Capacity-conservation / ghép không trùng đỉnh / không có cặp chặn theo preference |
| OGF / EGF | Hệ số đếm trực tiếp / hệ số chuẩn hóa factorial cho cấu trúc có nhãn |
| Sum-index convolution / Dirichlet convolution | Chỉ số i+j=k / chỉ số i·j=k |
| OR convolution / subset convolution | Cho phép hai tập giao nhau / yêu cầu hai tập rời nhau |
| Ordinary / min-plus convolution | Cộng các tích / lấy min của các tổng; không dùng chung NTT thường |
| Prefix function / prefix sum | Border chuỗi / tổng tích lũy mảng |
| Suffix Array / SAM / suffix tree | Thứ tự suffix / lớp endpos / trie suffix được nén |
| Substring / subsequence | Liên tiếp / có thể bỏ qua vị trí |
| Nim / misère Nim / loopy game | Luật kết thúc khác nhau, chu trình có thể cho hòa; không áp cùng công thức |

<a id="sources"></a>

## Nguồn từ Excel và tài liệu mở rộng

### A. Những workbook đã đọc

| Ký hiệu | File và sheet liên quan | Cách sử dụng trong roadmap |
| :--- | :--- | :--- |
| **X1** | `Bản sao của code cùng Coản Coản.xlsx`: `document`, `Tree & Graph`, `Mo, chia căn, ctdl`, `DP & Greedy`, `Math, hình, sweepline`, `Adhoc-Game, String`, `probability` | Blog kỹ thuật, chủ đề khó và các đầu mối toán/đồ thị/chuỗi |
| **X2** | `Link Em Phung Duc Nong 15p.xlsx`: `Template  Contest`, `Danh sách Thuật toán`, `No Type`, `String  Math  Geo` | Tài liệu VNOI, chủ đề cần hệ thống hóa, tutorial Codeforces/USACO và Sweep Line |
| **X3** | `master_cp_data.xlsx`, `master_cp_data_updated.xlsx`: `Roadmap_Hierarchy`, `Exercises` | Đối chiếu cây phân loại cũ và những tài liệu đã bị trộn vào thư viện bài |
| **X4** | `ICPC_OLP_Training_Deruck.xlsx`: các sheet chuyên đề và `trick lỏ & Template Note` | Đối chiếu độ phủ nhóm kiến thức đang luyện |

Link chuyển hướng Google/Facebook trong sheet được đọc để nhận diện URL đích; các tài liệu dưới đây dùng URL trực tiếp. Các link VNOI cũ không mở được qua công cụ duyệt đã được đối chiếu với kho nguồn chính thức [VNOI-Admin/vnoi_wiki](https://github.com/VNOI-Admin/vnoi_wiki) và dẫn sang bản nguồn đọc được trên GitHub. Các mục R được mở rộng thêm từ tài liệu thuật toán, không phải tất cả đều có sẵn trong Excel.

### B. Tutorial Codeforces và USACO được tìm từ Excel

| Chủ đề / tên bài đọc | Nguồn trực tiếp | Vị trí trong Excel |
| :--- | :--- | :--- |
| Tổng mục useful blogs | [CF 91363](https://codeforces.com/blog/entry/91363) | X1 `document!3`, trong URL hyperlink chuyển hướng |
| Collection of little techniques | [CF 100910](https://codeforces.com/blog/entry/100910) | X1 `document!8` |
| DP optimization N³ → N log²N | [CF 49691](https://codeforces.com/blog/entry/49691) | X1 `document!9` |
| Non-trivial DP Tricks and Techniques | [CF 47764](https://codeforces.com/blog/entry/47764) | X1 `document!10` |
| Reachability Tree / DSU-tree | [CF 85714](https://codeforces.com/blog/entry/85714) | X1 `document!11` |
| Quadrangle Inequality Properties | [CF 86306](https://codeforces.com/blog/entry/86306) | X1 `document!13` |
| Parallel Binary Search | [CF 45578](https://codeforces.com/blog/entry/45578) | X1 `document!14` |
| Slope Trick | [CF 47821](https://codeforces.com/blog/entry/47821) | X1 `document!17` |
| Mo's Algorithm on Trees | [CF 43230](https://codeforces.com/blog/entry/43230) | X1 `document!18` |
| Searching BIT by Binary Lifting | [CF 61364](https://codeforces.com/blog/entry/61364) | X1 `document!19`; X2 `Template  Contest!46` |
| Combinatorics Study Notes (1) | [CF 110376](https://codeforces.com/blog/entry/110376) | X1 `document!20` |
| Generating Functions, Part 1 | [CF 77468](https://codeforces.com/blog/entry/77468) | X1 `document!21` |
| Generating Functions, Part 2 | [CF 77551](https://codeforces.com/blog/entry/77551) | X1 `document!22` |
| Mo's algorithm and 3D Mo | [CF 83630](https://codeforces.com/blog/entry/83630) | X1 `document!23` |
| Segment Tree Beats | [CF 57319](https://codeforces.com/blog/entry/57319?locale=en) | X1 `document!27` |
| A bit more about palindromes | [CF 19193](https://codeforces.com/blog/entry/19193) | X1 `document!34` |
| Slope Trick, bài đọc có hướng dẫn | [USACO Guide](https://usaco.guide/adv/slope-trick?lang=cpp) | X2 `Template  Contest!32` |
| Sack / DSU on tree | [CF 44351](https://codeforces.com/blog/entry/44351) | X2 `Template  Contest!42` |
| Knapsack, Subset Sum and (max,+) Convolution | [CF 98663](https://codeforces.com/blog/entry/98663) | X2 `Template  Contest!43` |
| Bitset | [CF 73558](https://codeforces.com/blog/entry/73558) | X2 `Template  Contest!44` |
| Understanding Dinitz | [CF 104960](https://codeforces.com/blog/entry/104960) | X2 `Template  Contest!45` |
| Cartesian tree | [CF 112664](https://codeforces.com/blog/entry/112664) | X2 `No Type!141` |

Các nhãn ngắn trong sheet được giữ như đầu mối, nhưng chương kiến thức dựa trên nội dung của tài liệu. Đặc biệt `DSU-Tree` ở X1 là reachability/reconstruction tree; nó được tách khỏi sack. Roadmap cũng tách Slope Trick, CHT và Aliens/WQS thành ba ý tưởng khác nhau.

### C. Tài liệu VNOI tìm từ Excel

| Nhánh | Các bài đọc |
| :--- | :--- |
| Cấu trúc truy vấn | [Segment Tree](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/segment-tree-basic.md), [RMQ](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/rmq.md), [Chia căn](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/sqrt-decomposition.md) |
| Cây | [LCA/Binary Lifting](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/lca-binlift.md), [Euler Tour](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/graph-theory/euler-tour-on-tree.md), [HLD](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/data-structures/heavy-light-decomposition.md), [Centroid](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/graph-theory/centroid-decomposition.md) |
| Chuỗi | [Hash](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/hash.md), [KMP](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/kmp.md), [Aho–Corasick](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/aho-corasick.md), [Suffix Array](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/suffix-array.md), [Suffix Automaton](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/string/suffix-automaton.md) |
| DP | [DP cơ bản](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/dp/basic-dynamic-programming-1.md), [CHT](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/translate/wcipeg/Convex-Hull-Trick.md), [Các kỹ thuật tối ưu DP](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/dp/Mot-so-ky-thuat-toi-uu-hoa-thuat-toan-Quy-Hoach-Dong.md) |
| Hình học và biến đổi | [Geometry cơ bản](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/geometry/basic-geometry-2.md), [Convex Hull](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/translate/wcipeg/Convex-Hull.md), [Rời rạc hóa](https://github.com/VNOI-Admin/vnoi_wiki/blob/master/algo/trick/Roi-rac-hoa-va-ung-dung.md) |

Suffix Array/Suffix Automaton hiện nằm trong `algo/string/`, thay cho đường dẫn `algo/data-structures/` trong Excel. Aho–Corasick dùng bài đầy đủ tại `algo/string/aho-corasick.md`, thay cho bản dịch cũ còn ghi `IN PROGRESS`.

Vị trí gốc của phần lớn các link ở X2 `Danh sách Thuật toán`: CTDL hàng 44–50, cây 69–76, chuỗi 79–87, DP 89–99, hình học 103–107 và kỹ thuật khác 109–115.

### D. Nguồn mở rộng theo nhánh

| Nhánh | Tài liệu tác giả/nhóm biên soạn |
| :--- | :--- |
| Matroid | [Matroid intersection in simple words](https://codeforces.com/blog/entry/69287) |
| Dominator | [Dominator Tree](https://codeforces.com/blog/entry/22811) |
| Truy hồi | [Berlekamp–Massey](https://codeforces.com/blog/entry/61306), [Kitamasa](https://codeforces.com/blog/entry/88760) |
| Xác suất | [Sums and Expected Value I](https://codeforces.com/blog/entry/62690), [II](https://codeforces.com/blog/entry/62792) |
| Đa thức/FPS | [CP-Algorithms — Operations on Polynomials and Series](https://cp-algorithms.com/algebra/polynomial.html) |
| Hình học nâng cao | [Half-plane Intersection](https://cp-algorithms.com/geometry/halfplane-intersection.html), [Delaunay/Voronoi](https://cp-algorithms.com/geometry/delaunay.html) |
| Độ phủ rộng | [OI Wiki](https://en.oi-wiki.org/), [CP-Algorithms](https://cp-algorithms.com/), [VNOI Wiki](https://wiki.vnoi.info/) |

Nội dung là bản tổng hợp và sắp xếp kiến thức để học theo nhánh. Các nguồn được gắn theo chủ đề; một nguồn đơn lẻ không bao trùm mọi mục của một chương. Bài đọc có ví dụ trong nội dung gốc vẫn được dùng làm tài liệu lý thuyết ở đây.
