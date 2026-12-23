# C2. Metric dạng tỉ lệ

!!! abstract "Mục tiêu bài học"
    - Nhận ra khi nào đơn vị phân tích nhỏ hơn đơn vị chia nhóm.
    - Suy ra phương sai của tỉ số bằng phương pháp delta.
    - Ước lượng được công thức sai làm tăng báo động giả bao nhiêu.

!!! predict "Dự đoán trước khi đọc"
    Chia nhóm theo người dùng. Metric là CTR = tổng lượt nhấp / tổng lượt xem. Có 10 000 người và 80 000 lượt xem.

    Dùng công thức $\sqrt{p(1-p)/80\,000}$ để tính sai số chuẩn thì kết quả quá lớn, quá nhỏ hay vừa đúng?

## 1. Vấn đề

Công thức nhị thức coi 80 000 lượt xem là độc lập. Thực tế, các lượt xem của cùng một người giống nhau: có người nhấp liên tục, có người không bao giờ nhấp. Số thông tin thật vì vậy ít hơn 80 000 lượt.

!!! theorem "Mệnh đề C2.1 (hiệu ứng thiết kế)"
    Mỗi người có đúng $m$ quan sát, cùng phương sai $\sigma^2$, tương quan giữa hai quan sát của cùng một người là $\rho$. Với $K$ người, phương sai của trung bình chung là

    $$
    \frac{\sigma^2}{Km}\big(1+(m-1)\rho\big) .
    $$

??? proof "Chứng minh"
    Tổng của một người có phương sai

    $$
    m\sigma^2+m(m-1)\rho\sigma^2 = m\sigma^2(1+(m-1)\rho).
    $$

    Các người độc lập nên tổng chung có phương sai gấp $K$ lần. Chia cho $(Km)^2$. $\blacksquare$

Với $m=8$ và $\rho=0.1$, phương sai thật gấp 1.7 lần công thức nhị thức. Cỡ mẫu hiệu dụng là $80\,000/1.7\approx47\,000$, nằm giữa số người và số lượt xem. Sai số chuẩn bị báo quá nhỏ, nên báo động giả tăng.

## 2. Phương pháp delta

Số lượt xem mỗi người thường khác nhau và cũng ngẫu nhiên, nên cả tử lẫn mẫu đều dao động. Gọi $S_i$ là số lượt nhấp và $N_i$ là số lượt xem của người $i$. Metric là $R = \sum S_i/\sum N_i = \bar S/\bar N$.

!!! theorem "Định lý C2.2 (phương sai của tỉ số)"
    Với $K$ người độc lập cùng phân phối, đặt $r = \mu_S/\mu_N$. Khi $K$ lớn,

    $$
    \mathrm{Var}(R)\approx\frac{\mathrm{Var}(S-rN)}{K\mu_N^2}
    = \frac{1}{K\mu_N^2}\Big(\sigma_S^2-2r\,\sigma_{SN}+r^2\sigma_N^2\Big).
    $$

??? tip "Gợi ý"
    Viết $R-r = \frac{\bar S-r\bar N}{\bar N}$. Tử có kỳ vọng 0 và nhỏ, mẫu gần hằng số.

??? proof "Chứng minh"
    $R-r = \frac{\bar S-r\bar N}{\bar N}$ là đẳng thức chính xác. Đặt $W_i = S_i-rN_i$, có $E[W_i]=0$. Theo định lý giới hạn trung tâm, $\sqrt K\,\bar W$ hội tụ tới $\mathcal N(0,\mathrm{Var}(W))$. Theo luật số lớn, $\bar N\to\mu_N$. Định lý Slutsky cho $\sqrt K(R-r)\to\mathcal N(0,\mathrm{Var}(W)/\mu_N^2)$. Khai triển $\mathrm{Var}(S-rN)$ được dạng thứ hai. $\blacksquare$

Cách tính trong thực hành rất gọn: tạo phần dư $S_i-RN_i$ cho **từng người**, rồi tính độ lệch chuẩn của phần dư như một metric bình thường.

```python
import numpy as np
from abfound.sim import page_views
from abfound.stats import ratio_metric, ratio_test

rng = np.random.default_rng(0)
naive = delta = 0
for _ in range(1000):  # A/A
    treated, views, clicks = page_views(rng, 2000)
    delta += ratio_test(clicks, views, treated).p_value < 0.05
    p = clicks.sum() / views.sum()
    se = np.sqrt(p * (1 - p) * (1 / views[treated].sum() + 1 / views[~treated].sum()))
    diff = ratio_metric(clicks[treated], views[treated])[0]
    diff -= ratio_metric(clicks[~treated], views[~treated])[0]
    naive += abs(diff / se) > 1.96
print("báo động giả, công thức nhị thức:", naive / 1000)
print("báo động giả, phương pháp delta :", delta / 1000)
```

Công thức nhị thức cho báo động giả gần 20%. Phương pháp delta giữ gần 5%.

## 3. Hai cách định nghĩa tỉ lệ

- **Tỉ số của tổng:** $\sum S_i/\sum N_i$. Mỗi lượt xem có trọng số bằng nhau, người dùng nhiều chi phối kết quả.
- **Trung bình của tỉ số:** $\frac1K\sum S_i/N_i$. Mỗi người có trọng số bằng nhau, không cần phương pháp delta.

Hai metric này có thể đổi ngược chiều nhau. Chọn cách nào là quyết định về ý nghĩa, và phải chọn trước. Với tỉ số của tổng, cũng cần xem riêng mẫu số: CTR tăng có thể do lượt xem giảm.

## 4. Bootstrap

Khi công thức phức tạp, chẳng hạn với phân vị, có thể lấy mẫu lại. Nguyên tắc: **lấy mẫu lại theo đơn vị chia nhóm**, tức là theo người, không theo lượt xem.

```python
import numpy as np
from abfound.sim import page_views
from abfound.stats import ratio_metric

rng = np.random.default_rng(1)
_, views, clicks = page_views(rng, 3000)
pick = rng.integers(3000, size=(1000, 3000))
boot = clicks[pick].sum(axis=1) / views[pick].sum(axis=1)
print("bootstrap:", boot.std().round(5), "| delta:", round(ratio_metric(clicks, views)[1], 5))
```

Hai kết quả gần như trùng nhau, còn phương pháp delta nhanh hơn rất nhiều.

## 5. Tại Big Tech

**Microsoft.** Deng, Knoblich và Lu (2018) viết hướng dẫn thực hành về phương pháp delta cho metric trực tuyến, với bốn tình huống: metric tỉ số và phần trăm thay đổi, thí nghiệm chia theo cụm, metric phân vị, và nghiên cứu lặp trên cùng người khi thiếu dữ liệu. Họ xem phương pháp này là lựa chọn có công thức sẵn, tính rẻ hơn bootstrap ở quy mô lớn.

**Điều kiện để làm theo.** Chỉ cần gộp dữ liệu về một dòng mỗi người: tổng tử, tổng mẫu.

**Với công ty nhỏ.** Rà lại các báo cáo CTR, tỉ lệ chuyển đổi theo phiên, giá trị trung bình mỗi đơn. Nếu chia theo người mà tính sai số theo lượt, các kết quả "thắng" cũ cần được xem lại.

## 6. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Nhiều lượt xem nên mẫu rất lớn."** Cỡ mẫu hiệu dụng là $Km/(1+(m-1)\rho)$. Khi hành vi của một người rất ổn định ($\rho$ gần 1), con số này chỉ còn xấp xỉ số người.
    - **"Chia theo lượt xem để có nhiều mẫu hơn."** Khi đó người dùng thấy phiên bản thay đổi liên tục, và không đo được các metric theo người.
    - **"CTR tăng là tốt."** Có thể do mẫu số giảm. Luôn báo cáo kèm tử và mẫu.

## 7. Bài tập

1. **(Cơ bản)** Mỗi người 20 phiên, $\rho=0.3$. Sai số chuẩn thật gấp mấy lần công thức nhị thức?
2. **(Trung bình)** Chứng minh khi mọi $N_i$ bằng nhau, Định lý C2.2 trở về phương sai trung bình thông thường của $S_i/N_i$.
3. **(Trung bình)** Tìm ví dụ hai người dùng để tỉ số của tổng tăng còn trung bình của tỉ số giảm.
4. **(Quyết định)** Giá trị trung bình mỗi đơn tăng 6%, số đơn giảm 5%. Metric nào nên dùng để quyết định?

Kata đi kèm: `kata_6_ratio_se`. Lời giải: [Phần C](../loi-giai/c.md).

Nguồn: [Deng, Knoblich, Lu (2018)](https://arxiv.org/abs/1803.06336).
