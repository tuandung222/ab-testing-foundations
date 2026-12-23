# A2. Ước lượng và sai số

!!! abstract "Mục tiêu bài học"
    - Suy ra sai số chuẩn của hiệu trung bình từ chính việc chia ngẫu nhiên.
    - Biết khi nào xấp xỉ chuẩn đáng tin với dữ liệu lệch mạnh như doanh thu.

!!! predict "Dự đoán trước khi đọc"
    1. Muốn khoảng tin cậy hẹp đi một nửa thì cần gấp mấy lần số người?
    2. Doanh thu mỗi người: 95% bằng 0, vài người chi rất nhiều. Với 1000 người mỗi nhóm, kiểm định z có còn dùng được không?

## 1. Sai số đến từ đâu

Chạy lại cùng một thí nghiệm với một lần chia ngẫu nhiên khác sẽ cho $\bar Y_B-\bar Y_A$ khác. Độ lệch chuẩn của con số này qua mọi lần chia là **sai số chuẩn** (SE). Ta chỉ có một lần chia, nên phải ước lượng SE từ dữ liệu.

!!! theorem "Định lý A2.1 (phương sai Neyman)"
    Chia hoàn toàn ngẫu nhiên $n_1$ người vào B, $n_0$ người vào A, $N=n_1+n_0$. Khi đó

    $$
    \mathrm{Var}(\bar Y_B-\bar Y_A) = \frac{S_1^2}{n_1}+\frac{S_0^2}{n_0}-\frac{S_\tau^2}{N},
    $$

    với $S_1^2, S_0^2, S_\tau^2$ là phương sai (chia cho $N-1$) của $Y(1)$, $Y(0)$ và $\tau_i$ trên $N$ người.

??? tip "Gợi ý"
    Viết hiệu trung bình thành tổng theo $D_i$. Với chia cố định, $\mathrm{Var}(D_i)=\frac{n_1n_0}{N^2}$ và $\mathrm{Cov}(D_i,D_j) = -\frac{n_1n_0}{N^2(N-1)}$.

??? proof "Chứng minh"
    Đặt $u_i = \frac{Y_i(1)}{n_1}+\frac{Y_i(0)}{n_0}$. Khi đó $\bar Y_B-\bar Y_A = \sum_iD_iu_i-\text{hằng số}$. Dùng hiệp phương sai ở gợi ý:

    $$
    \mathrm{Var}\Big(\sum_iD_iu_i\Big) = \frac{n_1n_0}{N(N-1)}\sum_i(u_i-\bar u)^2 = \frac{n_1n_0}{N}S_u^2 .
    $$

    Có $S_u^2 = \frac{S_1^2}{n_1^2}+\frac{S_0^2}{n_0^2}+\frac{2S_{10}}{n_1n_0}$, và $S_\tau^2 = S_1^2+S_0^2-2S_{10}$ nên $2S_{10} = S_1^2+S_0^2-S_\tau^2$. Thay vào:

    $$
    \frac{n_1n_0}{N}S_u^2 = \frac1N\Big(\frac{n_0}{n_1}S_1^2+\frac{n_1}{n_0}S_0^2+S_1^2+S_0^2-S_\tau^2\Big) = \frac{S_1^2}{n_1}+\frac{S_0^2}{n_0}-\frac{S_\tau^2}{N}. \;\blacksquare
    $$

Số hạng $S_\tau^2$ cần cả hai kết quả tiềm năng của cùng một người nên không ước lượng được. Thực hành bỏ nó đi:

$$
\widehat{\mathrm{SE}} = \sqrt{\frac{s_B^2}{n_1}+\frac{s_A^2}{n_0}} .
$$

Vì $S_\tau^2\ge0$, công thức này không bao giờ quá lạc quan về trung bình. Nó chính xác khi hiệu ứng như nhau với mọi người.

SE tỉ lệ với $1/\sqrt n$. Trả lời câu dự đoán thứ nhất: muốn khoảng hẹp một nửa thì cần **gấp bốn** số người.

## 2. Xấp xỉ chuẩn với dữ liệu lệch

Kiểm định z cần $\bar Y$ gần phân phối chuẩn. Nó **không** cần $Y$ có phân phối chuẩn. Câu hỏi là trung bình của dữ liệu lệch trở nên cân đối nhanh đến mức nào.

!!! theorem "Mệnh đề A2.2 (độ bất đối xứng của trung bình)"
    Nếu $Y$ có độ bất đối xứng (skewness) $\gamma = E[(Y-\mu)^3]/\sigma^3$ thì trung bình của $n$ quan sát độc lập có độ bất đối xứng $\gamma/\sqrt n$. Hiệu trung bình của hai nhóm độc lập cùng cỡ $n$ và cùng phân phối có độ bất đối xứng bằng 0.

??? proof "Chứng minh"
    Với các biến độc lập có trung bình 0, moment bậc ba cộng được vì mọi số hạng chéo chứa một thừa số có kỳ vọng 0. Vậy moment bậc ba của tổng là $n\gamma\sigma^3$, độ lệch chuẩn của tổng là $\sigma\sqrt n$, tỉ số là $\gamma n/n^{3/2}$. Với hiệu của hai nhóm, hai moment bậc ba bằng nhau và trái dấu nên triệt tiêu. $\blacksquare$

Phần thứ hai giải thích vì sao A/B test **chia đều** chịu được dữ liệu lệch tốt hơn nhiều so với khoảng tin cậy cho một nhóm riêng lẻ. Chia 1:99 mất lợi thế này: nhóm nhỏ quyết định gần như toàn bộ độ bất đối xứng.

```python
import numpy as np
from scipy.stats import skew
from abfound.sim import revenue

rng = np.random.default_rng(0)
print("độ bất đối xứng của doanh thu:", skew(revenue(rng, 1_000_000)).round(1))


def false_positive(n_b, n_a, sims=4000):
    b, a = revenue(rng, sims * n_b), revenue(rng, sims * n_a)
    b, a = b.reshape(sims, n_b), a.reshape(sims, n_a)
    se = np.sqrt(b.var(axis=1, ddof=1) / n_b + a.var(axis=1, ddof=1) / n_a)
    z = (b.mean(axis=1) - a.mean(axis=1)) / se
    return (z > 1.96).mean(), (z < -1.96).mean()


print("chia đều 1000:1000 ->", false_positive(1000, 1000))
print("chia lệch 100:5000 ->", false_positive(100, 5000, sims=2000))
```

Khi chia đều, tổng báo động giả gần 5% hoặc thấp hơn. Khi chia lệch, sai lầm dồn về một phía và tổng cao hơn nhiều mức 5%.

## 3. Xử lý metric đuôi dài

Vài khách hàng chi rất nhiều có thể chi phối phương sai, làm thí nghiệm gần như không phát hiện được gì.

| Cách | Được | Mất |
|---|---|---|
| Chặn trên (*capping*) ở một ngưỡng định trước | Phương sai giảm mạnh | Đo metric khác: doanh thu đã chặn |
| Đổi sang tỉ lệ mua hàng | Ổn định, dễ hiểu | Bỏ qua giá trị đơn hàng |
| Lấy log của (1 + doanh thu) | Giảm lệch | Khó đổi về tiền, có thể đổi dấu so với tổng doanh thu |
| Giữ nguyên, tăng mẫu | Đúng câu hỏi gốc | Tốn thời gian |

Ngưỡng chặn phải định **trước** khi xem kết quả theo nhóm, chẳng hạn phân vị 99.9 của tháng trước. Chọn ngưỡng sau khi thấy kết quả là một dạng chọn lọc.

## 4. Tại Big Tech

**Bing.** Trong paper về CUPED (2013), nhóm Microsoft cho biết các chênh lệch chỉ bằng một phần nhỏ của một phần trăm vẫn có thể rất quan trọng với kinh doanh, và không hiếm thí nghiệm ảnh hưởng tới hàng triệu đô la doanh thu mỗi năm. Vì vậy họ đầu tư nhiều vào việc giảm sai số.

**Điều kiện để làm theo.** Phát hiện mức thay đổi tương đối 0.1% thường cần từ hàng chục triệu người dùng trở lên.

**Với công ty nhỏ.** Hãy thử những thay đổi đủ lớn để tạo khác biệt vài phần trăm trở lên. Tối ưu màu nút khi có 5000 người dùng mỗi tuần gần như chắc chắn chỉ thấy nhiễu.

## 5. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"n > 30 là đủ để dùng phân phối chuẩn."** Số người cần có phụ thuộc độ bất đối xứng. Doanh thu trong ví dụ trên cần nhiều hơn 30 rất nhiều.
    - **"Dữ liệu không chuẩn thì phải dùng kiểm định phi tham số."** Mann-Whitney trả lời câu hỏi khác: xác suất một người ở B cao hơn một người ở A. Nếu quyết định dựa trên tổng doanh thu thì cần so trung bình.
    - **"Độ lệch chuẩn và sai số chuẩn là một."** Độ lệch chuẩn mô tả khác biệt giữa người với người. Sai số chuẩn mô tả độ dao động của ước lượng, và nhỏ dần khi thêm người.

## 6. Bài tập

1. **(Cơ bản)** Tỉ lệ chuyển đổi 5% ở cả hai nhóm, 10 000 người mỗi nhóm. Tính SE của hiệu.
2. **(Trung bình)** Kiểm tra Định lý A2.1 trên 4 người của bài tập A1 bằng cách liệt kê 6 cách chia.
3. **(Trung bình)** Với tổng $N$ người cố định và $S_1=S_0$, chứng minh chia đều cho SE nhỏ nhất. Chia 10:90 làm phương sai tăng bao nhiêu lần?
4. **(Quyết định)** Doanh thu tăng 8%, nhưng bỏ một khách hàng ra thì chỉ tăng 1%. Bạn báo cáo thế nào?

Kata đi kèm: `kata_1_standard_error`. Lời giải: [Phần A](../loi-giai/a.md).

Nguồn: [Deng, Xu, Kohavi, Walker (2013)](https://exp-platform.com/cuped/).
