# mms-lab

**Hằng số sắc trong bài toán Manickam–Miklós–Singhi** — phòng thí
nghiệm **exact** bằng thư viện chuẩn Python thuần (mọi tỉ lệ là
`fractions.Fraction`).

> English summary: exact laboratory on the Manickam–Miklós–Singhi
> problem (Shiao Liu, arXiv:2612.40513, abstract only). For a zero-sum
> list of length `n`, the abstract reports that the minimum
> proportion of `k`-subsets with nonnegative sum is `k/n` whenever
> `3n > 10k`, sharp already for triples. This lab verifies the
> mechanism exactly on structured families: the one-spike list
> `(n-1, -1, ..., -1)` attains `k/n` for every `n, k`; the two-level
> family (`p` copies of `n-p`, `n-p` copies of `-p`) has closed-form
> proportion and goes below `k/n` exactly up to a largest `n` with
> `3n <= 10k` (e.g. `7/24 < 3/10` at `n=10, k=3`, `42/143 < 4/13` at
> `n=13, k=4`), always with `p = n-3` at that boundary, and never
> below `k/n` when `3n > 10k` (checked `k <= 10, n < 60`). Bounded
> integer censuses, a three-level rational grid, seeded random-level
> search and exact perturbation around arrangement vertices all
> recover the same minima and never break the bound above threshold.
> Conditional success probabilities average to the overall proportion
> and are monotone in the weight. The unique non-spike two-level
> equality case above threshold (`k <= 8, n < 40`) is `n=7, k=2,
> p=4`.

## Nguồn cảm hứng và phạm vi

Bài báo: *The sharp uniform constant in the Manickam-Miklós-Singhi
problem* (Shiao Liu, arXiv:2612.40513, nộp 24/12/2026). Lab này
**chỉ đọc abstract**, không đọc toàn văn và không chạy mã kiểm
chứng đi kèm. Abstract khẳng định: tỉ lệ tối thiểu của các tập con
`k` phần tử có tổng không âm, trên mọi danh sách tổng 0 độ dài `n`,
bằng `k/n` khi `3n > 10k`, và hằng số sắc ngay cả với bộ ba; chứng
minh dùng lấy mẫu các mở rộng của một tập và các tập rời nó, đếm
theo hai/ba trọng số lớn nhất, tính toán hữu hạn exact và năm bất
đẳng thức "seven-sum" từ văn liệu (khẳng định của tác giả; lab
không tái lập chứng minh, các bất đẳng thức seven-sum hay kiểm
chứng hữu hạn gốc — cần toàn văn).

Định nghĩa dùng trong lab: danh sách `x` độ dài `n`, tổng đúng 0
(trên số hữu tỉ), tỉ lệ là số tập con `k` phần tử có tổng `>= 0`
chia cho `C(n, k)`, tính exact. Miền giá trị của danh sách trong
bài báo abstract không ghi rõ; lab làm trên số hữu tỉ và ghi rõ
phạm vi từng bảng.

## Phát hiện chính

1. **Spike đạt `k/n` ở mọi `(n, k)` — sắc là hiển nhiên, khó là
   cận dưới.** Danh sách `(n-1, -1, ..., -1)`: tập con `k` phần tử
   không âm khi và chỉ khi chứa spike, tỉ lệ đúng
   `C(n-1, k-1)/C(n, k) = k/n` (kiểm exact `n <= 30`, mọi `k`).
   Vậy minimum không bao giờ vượt `k/n`; nội dung định lý là chiều
   ngược lại khi `3n > 10k`.

2. **Họ hai mức phá cận đúng tới biên `3n <= 10k`, và chỉ tới đó.**
   `p` bản sao của `n-p`, `n-p` bản sao của `-p`: tập con chứa `j`
   phần tử lớn có tổng `jn - kp`, không âm iff `j >= ceil(kp/n)` —
   dạng đóng khớp đếm trực tiếp mọi `n < 13`. Quét `n <= 60`:
   `n` lớn nhất còn có danh sách hai mức dưới `k/n` là
   `5, 10, 13, 16, 19, 22, 25` cho `k = 2..8` — luôn thỏa
   `3n <= 10k` và `n` kế tiếp phía trên ngưỡng thì sạch; kiểm
   `k <= 10, n < 60` không ca nào dưới `k/n` khi `3n > 10k`.
   Ví dụ biên: `n=10, k=3` tỉ lệ `7/24 < 3/10`; `n=13, k=4`:
   `42/143 < 4/13`; `n=16, k=5`: `33/112 < 5/16`. Tại `n` lớn nhất
   đó, argmin luôn là `p = n-3` (đúng ba trọng số âm lớn) cho
   `k = 3..15`, tỉ số min/`(k/n)` dao động theo `k mod 3`
   (`35/36, 21/22, 33/35, 143/153, ...` rồi nhảy `154/155` ở
   `k=10`). Nhưng không phải mọi `n` dưới ngưỡng đều phá được:
   `k=3` chỉ phá ở `n ∈ {4,5,7,8,10}`, `n=6, 9` họ hai mức không
   xuống dưới `k/n`.

3. **Đẳng thức trên ngưỡng không chỉ có spike.** Trong họ hai mức
   (`k <= 8, n < 40, 3n > 10k`) ca đẳng thức không-phải-spike duy
   nhất là `n=7, k=2, p=4` (bốn số `3`, ba số `-4`, tỉ lệ `2/7`).
   Tìm kiếm ngẫu nhiên còn bắt được họ đẳng thức rộng hơn ở
   `n=14, k=4`: `(38/7, 10/7, -4/7 ×12)` tỉ lệ đúng `2/7` — một
   spike đủ lớn cộng một trọng số dương thứ hai quá nhỏ để cứu bất
   kỳ tập con nào không chứa spike. Nhiễu spike cũng cho cao
   nguyên đẳng thức: chuyển `eps <= 5/2` từ spike sang một trọng
   số nhỏ (`n=11, k=3`) tỉ lệ giữ nguyên `3/11`, tới `eps=3` mới
   nhảy `27/55`.

4. **Census nguyên bị chặn không thấy cực trị.** Danh sách nguyên
   không tăng trong `[-2,2]^n` tổng 0: minimum là `10/21` (`n=7,
   k=2`), `1/2` (`n=10, k=3`), `5/11` (`n=11, k=3`), `31/66`
   (`n=11, k=4`) — xa trên `k/n`, 0 vi phạm, vì tỉ số spike
   `(n-1):1` không nằm trong hộp bị chặn. Mở hộp `[-3,3]` ở
   `n=11, k=3` (480 danh sách) minimum `14/33` vẫn trên `3/11`.
   Bài học: cực trị MMS sống ở tỉ số trọng số lớn, census hộp nhỏ
   chỉ kiểm được tính không-vi-phạm chứ không chạm hằng số.

5. **Ba mức và ngẫu nhiên đều dừng đúng ở cùng minimum.** Lưới ba
   mức hữu tỉ (bước `1/20`): `n=10, k=3` tốt nhất `7/24` và
   `n=13, k=4` tốt nhất `42/143` — đúng optimum hai mức, không
   thấp hơn; phía trên ngưỡng `n=11, k=3` và `n=14, k=4` dừng đúng
   `3/11`, `2/7`. Tìm kiếm mức ngẫu nhiên có seed (4.000 danh sách
   mỗi ô, căn giữa exact): dưới ngưỡng bắt đúng `7/24, 42/143,
   33/112`; trên ngưỡng dừng đúng `k/n`, không phá.

6. **Xác suất thành công có điều kiện: trung bình là tỉ lệ, đơn
   điệu theo trọng số.** `cond_i` = tỉ lệ tập con `k` phần tử chứa
   `i` có tổng không âm. Trung bình `cond_i` bằng đúng tỉ lệ tổng
   (mỗi tập tốt đếm `k` lần) và `cond_i` đơn điệu theo `x_i`
   (0 vi phạm trong 300 danh sách ngẫu nhiên; đẳng thức trung bình
   đúng mọi ca). Spike `n=11, k=3`: `cond = (1, 1/5, ..., 1/5)`;
   danh sách phá cận `n=10, p=7`: bảy vị trí lớn `5/12`, ba vị trí
   âm `0` — thất bại dồn hết vào các trọng số nhỏ nhất, đúng hướng
   abstract mô tả khi đếm theo trọng số lớn nhất.

7. **Đỉnh arrangement phải nhiễu mới đọc được.** Đếm tổng dương
   ngặt ngay tại đỉnh của arrangement siêu phẳng {tổng tập con
   `= 0`} cho số thấp giả (nhiều tổng triệt tiêu tại đỉnh, nhiễu
   generic lật khoảng nửa thành dương). Lab liệt kê đỉnh exact
   bằng khử Gauss `Fraction` (`n=6, k=3`: 40 đỉnh; `n=7, k=2`:
   1.386 đỉnh) rồi nhiễu exact quanh đỉnh: minimum trên các danh
   sách thật thu được là `1/2 = k/n` và `2/7 = k/n`.

8. **Ablation.** Đối ngẫu bù: số tập con `k` phần tử tổng `>= 0`
   bằng số tập con `n-k` phần tử tổng `<= 0` (bù đổi dấu tổng).
   `>= 0` so `> 0` chịu lực ở danh sách 0 (tỉ lệ `1` so `0`) nhưng
   không ở spike. Bỏ tổng-0: dịch spike xuống `4` mỗi tọa độ tỉ lệ
   sụp `3/11 -> 0`; dịch nhỏ `1/10` chưa đổi tỉ lệ — cận cần tổng
   đúng 0 chứ không chỉ xấp xỉ theo nghĩa tỉ lệ liên tục.

## Chạy

```bash
python3 -m unittest discover -s tests   # 20 test
python3 -m benchmarks.bench             # 10 bảng, ~42 giây
```

Thư viện chuẩn thuần, không phụ thuộc ngoài. Đếm theo nhóm giá trị
bằng nhau (`proportion_grouped`) thay cho liệt kê `C(n, k)` tập con
khi ít mức phân biệt — khớp đếm trực tiếp trong test.

## Việc tiếp (v0.2)

Đọc toàn văn đối chiếu miền giá trị danh sách, ví dụ sắc gốc và năm
bất đẳng thức seven-sum; chứng minh dạng đóng cho `n` lớn nhất phá
cận của họ hai mức theo `k mod 3`; phân loại đẳng thức trên ngưỡng
(họ spike mở rộng); đỉnh arrangement `n=7, k=3` bằng phá đối xứng
sắp xếp; cận dưới cho `cond_1` theo trọng số lớn nhất kiểu lấy mẫu
mở rộng/rời nhau trong abstract.
