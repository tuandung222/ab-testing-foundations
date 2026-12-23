# Lời giải phần D

## D1

**Bài 1.** `crossing_probability([1.96] * 3)[-1]` cho 10.7%, thấp hơn cận 15%. Các lần xem dùng chung dữ liệu nên các sai lầm trùng nhau một phần.

**Bài 2.** Khoảng 5.8%. Mức tăng nhỏ vì luật chỉ cho thêm một lần xem, trong một vùng hẹp. Nhưng nó vẫn vượt mức đã công bố, và thực tế hiếm khi dừng ở một lần kéo dài.

```python
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(0)
z1, w = rng.normal(size=(2, 1_000_000))
p1 = 2 * norm.sf(np.abs(z1))
p2 = 2 * norm.sf(np.abs(z1 + w) / np.sqrt(2))
extend = (p1 > 0.05) & (p1 < 0.10)
print(((p1 < 0.05) | (extend & (p2 < 0.05))).mean())
```

**Bài 3.** Phần dữ liệu mới chiếm $\frac{M-1}{M}$, nên $Z_k = \frac{Z_{k-1}}{\sqrt M}+\sqrt{\tfrac{M-1}M}\,W_k$ và $\rho_M = P\big(|W|>c\sqrt{M/(M-1)}\big)$. Khi $M$ lớn, mỗi lần xem gần như là một thí nghiệm độc lập, và $\rho_M$ tiến tới $P(|W|>c)=5\%$ với $c=1.96$.

**Bài 4.** Một cách viết: "Kết quả ngày 5 đang nghiêng về bản B, nhưng con số mỗi ngày còn dao động nhiều. Nếu cứ thấy đẹp là dừng thì ta sẽ thường xuyên chọn nhầm bản không tốt hơn. Kế hoạch là chạy đủ hai tuần, còn chín ngày nữa. Mình đề nghị giữ nguyên lịch và chỉ dừng sớm nếu có dấu hiệu gây hại. Nếu cần ra mắt sớm vì lý do kinh doanh, ta có thể quyết định vậy, nhưng nên ghi rõ là chưa đủ bằng chứng."

## D2

**Bài 1.** Pocock dùng ngưỡng 2.41, dừng ở lần 3 vì $2.5>2.41$. O'Brien-Fleming có ngưỡng 2.63 ở lần 3, nên chưa dừng, và dừng ở lần 4 vì $2.4>2.28$. Hai cách cho quyết định khác nhau trên cùng dữ liệu, nên phải chọn trước. Nếu không dừng ở lần 4, lần 5 vẫn vượt 2.04.

**Bài 2.** $\frac{r_n^2}{V_n} = \frac{V_n+\tau^2}{\tau^2}\big(2\ln\frac1\alpha+\ln\frac{V_n+\tau^2}{V_n}\big)$. Khi $V_n\to0$, thừa số đầu tiến tới 1, logarit tiến tới vô cùng. Định lý D1.1 nói rằng mọi ngưỡng cố định đều bị vượt nếu chờ đủ lâu, nên ngưỡng hợp lệ buộc phải tăng.

**Bài 3.** Với tiên nghiệm phẳng, $P(\theta>0\mid\text{dữ liệu})=\Phi(z)$. Hậu nghiệm vượt 97.5% khi và chỉ khi $z>1.96$, nên đây chính là luật ở bài D1: khoảng 24.8% với 20 lần xem.

**Bài 4.** Dùng khoảng tin cậy luôn hợp lệ cho tỉ lệ lỗi, vì cảnh báo được xem liên tục và phải kịp thời. Đặt mức hại tối thiểu đáng cảnh báo, chọn $\tau$ gần mức đó. Cảnh báo mạnh khi cận dưới của mức tăng lớn hơn 0. Có thể dùng $\alpha$ lớn hơn 5%, vì báo nhầm chỉ tốn công kiểm tra, còn bỏ sót thì người dùng chịu.

## D3

**Bài 1.** Bonferroni với ngưỡng $0.01$: chỉ bác bỏ $0.001$. BH so với $0.01, 0.02, 0.03, 0.04, 0.05$: $k=3$ là lớn nhất thỏa điều kiện ($0.021\le0.03$), bác bỏ ba giả thuyết đầu.

**Bài 2.** Hiệu là 1%, SE $=\sqrt{0.8^2+0.8^2}=1.13\%$, $z=0.88$. Chưa có bằng chứng hai nền tảng khác nhau, dù Android có ý nghĩa ($z=2.5$) còn iOS thì không ($z=1.25$).

**Bài 3.** $a=1.96$, $\frac{\varphi(1.96)}{1-\Phi(1.96)} = \frac{0.0584}{0.025} = 2.34$.

**Bài 4.** (1) Thổi phồng do chọn lọc: co ước lượng theo kho thí nghiệm, hoặc lặp lại vài kết quả lớn nhất. (2) Hiệu ứng đo trên một phần người dùng nhưng được cộng như áp dụng cho tất cả: quy đổi lại theo tỉ lệ người bị ảnh hưởng. (3) Hiệu ứng giảm dần hoặc các tính năng lấy doanh thu của nhau: so nhóm holdout với phần còn lại. Cũng cần kiểm tra con số +4% của tài chính có so cùng kỳ và loại trừ mùa vụ không.
