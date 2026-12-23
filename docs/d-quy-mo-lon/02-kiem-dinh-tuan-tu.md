# D2. Kiểm định tuần tự

!!! abstract "Mục tiêu bài học"
    - So được hai hướng cho phép xem giữa chừng: định trước số lần xem, và hợp lệ ở mọi thời điểm.
    - Chứng minh vì sao một martingale cho phép dừng bất cứ lúc nào.
    - Biết cái giá phải trả là độ rộng khoảng tin cậy hoặc số người.

!!! predict "Dự đoán trước khi đọc"
    1. Ngưỡng cố định 1.96 cho phép một lần xem. Muốn xem 5 lần mà vẫn giữ 5%, ngưỡng chung phải là bao nhiêu?
    2. Có phương pháp nào cho xem vô hạn lần mà báo động giả vẫn không quá 5% không?

## 1. Định trước số lần xem

Thay một ngưỡng 1.96 bằng dãy ngưỡng $c_1,\dots,c_K$ sao cho tổng xác suất vượt ở bất kỳ lần nào bằng 5%. Hai cách phân bổ kinh điển, với $K=5$:

| Lần xem | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Pocock | 2.41 | 2.41 | 2.41 | 2.41 | 2.41 |
| O'Brien-Fleming | 4.56 | 3.23 | 2.63 | 2.28 | 2.04 |

Pocock dễ dừng sớm nhưng khắt khe ở lần cuối. O'Brien-Fleming chỉ cho dừng sớm khi bằng chứng rất mạnh, đổi lại lần cuối gần như kiểm định thường. Với cỡ mẫu vốn cho lực 80% ở một lần xem, năm lần xem theo O'Brien-Fleming còn 79%, theo Pocock còn 71%.

```python
import numpy as np
from abfound.sequential import constant_bound, crossing_probability, obrien_fleming_bounds

obf = obrien_fleming_bounds(5)
print("Pocock         :", round(constant_bound(5), 2))
print("O'Brien-Fleming:", obf.round(2))
print("báo động giả   :", crossing_probability(obf)[-1].round(3))
print("lực kiểm định  :", crossing_probability(obf, drift=2.80)[-1].round(2))
```

Với phần lớn nhóm sản phẩm, O'Brien-Fleming với vài lần xem hằng tuần là lựa chọn hợp lý. Phiên bản *alpha spending* mở rộng ý này cho trường hợp thời điểm xem không cách đều.

## 2. Hợp lệ ở mọi thời điểm

Muốn xem bất cứ lúc nào, cần một đại lượng khó lớn lên khi không có hiệu ứng, dù chờ bao lâu.

!!! theorem "Định lý D2.1 (bất đẳng thức Ville)"
    Nếu $\Lambda_n\ge0$ là martingale với $E[\Lambda_0]=1$ thì với mọi $\alpha\in(0,1)$,

    $$
    P\big(\exists n:\ \Lambda_n\ge1/\alpha\big)\le\alpha .
    $$

??? tip "Gợi ý"
    Tưởng tượng một trò chơi công bằng với vốn ban đầu là 1. Dừng ngay khi vốn đạt $1/\alpha$. Kỳ vọng vốn khi dừng là bao nhiêu?

??? proof "Chứng minh"
    Cố định $N$. Gọi $T$ là lần đầu $\Lambda_n\ge1/\alpha$, và dừng tại $T\wedge N$. Martingale dừng ở thời điểm bị chặn giữ nguyên kỳ vọng: $E[\Lambda_{T\wedge N}]=1$. Vì $\Lambda\ge0$ và $\Lambda_T\ge1/\alpha$ khi $T\le N$, ta có $1\ge\frac1\alpha P(T\le N)$. Cho $N\to\infty$. $\blacksquare$

Cách hiểu: $\Lambda_n$ là số tiền của người đặt cược chống lại $H_0$. Nếu $H_0$ đúng, trò chơi công bằng, và cơ hội nhân vốn lên 20 lần không quá 1/20, dù chơi bao lâu.

## 3. Đại lượng cụ thể cho A/B test

Gọi $D_n$ là hiệu trung bình sau $n$ người mỗi nhóm, $V_n = 2\sigma^2/n$ là phương sai của nó. So khả năng của dữ liệu khi hiệu ứng là $\theta$ với khi hiệu ứng là 0, rồi lấy trung bình theo $\theta\sim\mathcal N(0,\tau^2)$.

!!! theorem "Định lý D2.2 (tỉ số hợp lý trộn)"
    Với dữ liệu chuẩn có phương sai đã biết,

    $$
    \Lambda_n = \sqrt{\frac{V_n}{V_n+\tau^2}}\;\exp\!\Big(\frac{\tau^2D_n^2}{2V_n(V_n+\tau^2)}\Big)
    $$

    là martingale dưới $H_0$ với kỳ vọng 1. Do đó khoảng $D_n\pm r_n$ với

    $$
    r_n = \sqrt{\frac{V_n(V_n+\tau^2)}{\tau^2}\Big(2\ln\frac1\alpha+\ln\frac{V_n+\tau^2}{V_n}\Big)}
    $$

    chứa hiệu ứng thật **đồng thời với mọi** $n$ với xác suất ít nhất $1-\alpha$.

??? proof "Chứng minh"
    Với $\theta$ cố định, tỉ số hợp lý của $D_n$ là $L_n(\theta) = \exp\big(\frac{\theta D_n}{V_n}-\frac{\theta^2}{2V_n}\big)$. Vì $D_n/V_n = \frac{1}{2\sigma^2}\sum_{i\le n}(\text{hiệu của cặp } i)$ là tổng các số hạng độc lập, $L_n(\theta)$ là tích các tỉ số hợp lý của từng cặp, mỗi thừa số có kỳ vọng 1 dưới $H_0$. Vậy $L_n(\theta)$ là martingale. Trung bình theo $\theta$ với trọng số không đổi vẫn là martingale.

    Tính tích phân: $\int L_n(\theta)\frac{1}{\sqrt{2\pi}\tau}e^{-\theta^2/2\tau^2}d\theta$ là tích phân Gauss với hệ số bậc hai $\frac12\big(\frac1{V_n}+\frac1{\tau^2}\big)$ và bậc nhất $\frac{D_n}{V_n}$, cho đúng biểu thức trên.

    Với hiệu ứng thật $\theta_0$, áp dụng kết quả cho $D_n-\theta_0$ và Định lý D2.1: với xác suất ít nhất $1-\alpha$, $\Lambda_n(D_n-\theta_0)<1/\alpha$ với mọi $n$. Lấy log và giải theo $|D_n-\theta_0|$ được $r_n$. $\blacksquare$

p-value luôn hợp lệ là $p_n = \min(1,\,1/\max_{j\le n}\Lambda_j)$. Nó chỉ giảm theo thời gian, và $P(\exists n: p_n\le\alpha)\le\alpha$.

```python
import numpy as np
from abfound.sequential import always_valid_p, always_valid_radius, running_difference

rng = np.random.default_rng(0)
diff, var = running_difference(rng, sims=10_000, looks=200, per_look=100)  # A/A
print("xem 200 lần, p thường   :", (np.abs(diff / np.sqrt(var)) > 1.96).any(axis=1).mean())
print("xem 200 lần, luôn hợp lệ:", (always_valid_p(diff, var, tau=0.1)[:, -1] < 0.05).mean())
print(
    "độ rộng so với SE       :",
    (always_valid_radius(var, 0.1) / np.sqrt(var))[[9, 99, 199]].round(2),
)
```

## 4. Cái giá

Trong ví dụ trên, khi đã có đủ dữ liệu, nửa độ rộng của khoảng luôn hợp lệ là khoảng 3 đến 3.5 lần SE, thay vì 1.96. Lúc còn ít dữ liệu, con số này lớn hơn nữa. Với cùng số người thì ít phát hiện được hơn. Đổi lại, hiệu ứng lớn được phát hiện sớm hơn nhiều so với ngày kết thúc đã định.

![Độ rộng khoảng tin cậy thường, và khoảng luôn hợp lệ, theo số người](../assets/d2-khoang-tin-cay.svg)

Tham số $\tau$ nên đặt gần cỡ hiệu ứng thường gặp. Chọn sai $\tau$ làm khoảng rộng hơn nhưng không làm mất tính hợp lệ.

| Tình huống | Nên dùng |
|---|---|
| Phân tích thủ công, một lần | Kiểm định thường, ngày kết thúc cố định |
| Có lịch xem hằng tuần | O'Brien-Fleming hoặc alpha spending |
| Bảng kết quả cập nhật liên tục, nhiều người xem | Luôn hợp lệ |
| Theo dõi sự cố sau khi ra bản mới | Luôn hợp lệ, cho các metric bảo vệ |

## 5. Tại Big Tech

**Optimizely.** Johari, Pekelis và Walsh phát triển p-value luôn hợp lệ dựa trên tỉ số hợp lý trộn, và cho biết phương pháp đã chạy trên hàng trăm nghìn thí nghiệm của một nền tảng thương mại.

**Netflix.** Lindon, Ham, Tingley và Bojinov mở rộng ý tưởng cho mô hình tuyến tính: vừa điều chỉnh theo biến trước thí nghiệm như CUPED, vừa cho phép xem ở mọi thời điểm, không cần biết trước phương sai. Họ minh họa trên dữ liệu A/B test thật của Netflix.

**Với công ty nhỏ.** Bắt đầu bằng O'Brien-Fleming với số lần xem định trước. Phương pháp luôn hợp lệ đáng dùng khi đã có bảng kết quả tự động.

## 6. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Kiểm định tuần tự luôn tiết kiệm mẫu."** Khi hiệu ứng nhỏ hoặc bằng 0, nó cần nhiều người hơn kiểm định cố định.
    - **"Dừng sớm hợp lệ nên ước lượng cũng không chệch."** Ước lượng điểm lúc dừng vẫn có xu hướng cao. Hãy báo cáo khoảng tin cậy.
    - **"Phương pháp Bayes tự động miễn nhiễm với việc xem giữa chừng."** Hậu nghiệm vẫn đúng nếu tiên nghiệm đúng. Tỉ lệ báo động giả của luật "dừng khi xác suất thắng trên 95%" thì vẫn tăng theo số lần xem.

## 7. Bài tập

1. **(Cơ bản)** Năm lần xem, z lần lượt là 1.5, 2.3, 2.5, 2.4, 2.2. Pocock và O'Brien-Fleming dừng ở đâu?
2. **(Trung bình)** Với $\tau$ cố định, chứng minh $r_n/\sqrt{V_n}\to\infty$ khi $n\to\infty$. Liên hệ với Định lý D1.1.
3. **(Khó)** Mô phỏng luật "dừng khi hậu nghiệm $P(\theta>0)>97.5\%$ hoặc dưới 2.5%" với tiên nghiệm phẳng, xem 20 lần. Tỉ lệ báo động giả bằng bao nhiêu và vì sao trùng với bài D1?
4. **(Quyết định)** Đội vận hành muốn cảnh báo nếu bản mới làm tăng tỉ lệ lỗi. Chọn phương pháp và giải thích.

Kata đi kèm: `kata_8_always_valid`. Lời giải: [Phần D](../loi-giai/d.md).

Nguồn: [Johari, Pekelis, Walsh (2015)](https://arxiv.org/abs/1512.04922), [Lindon và cộng sự (2022)](https://arxiv.org/abs/2210.08589).
