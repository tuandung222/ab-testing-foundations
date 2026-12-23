# Xác suất cần dùng

Trang này gom các kết quả được dùng lại nhiều lần trong bài giảng.

## Kỳ vọng và phương sai

- $E[aX+bY]=aE[X]+bE[Y]$, không cần độc lập.
- Phương sai của tổng:

    $$
    \mathrm{Var}(aX+bY)=a^2\mathrm{Var}(X)+b^2\mathrm{Var}(Y)+2ab\,\mathrm{Cov}(X,Y).
    $$

- Trung bình của $n$ quan sát độc lập có phương sai $\sigma^2/n$.
- Kỳ vọng lặp: $E[Y]=E\big[E[Y\mid X]\big]$.

## Phân phối chuẩn

Mật độ $\varphi(z)=\frac{1}{\sqrt{2\pi}}e^{-z^2/2}$, hàm phân phối $\Phi$, và $\varphi'(z)=-z\varphi(z)$.

| $\alpha$ hai phía | 10% | 5% | 1% |
|---|---:|---:|---:|
| $z_{1-\alpha/2}$ | 1.645 | 1.960 | 2.576 |

| Lực kiểm định | 80% | 90% | 95% |
|---|---:|---:|---:|
| $z_{1-\beta}$ | 0.842 | 1.282 | 1.645 |

## Ba định lý giới hạn

- **Luật số lớn:** trung bình mẫu hội tụ về kỳ vọng.
- **Giới hạn trung tâm:** $\sqrt n(\bar X-\mu)$ hội tụ về $\mathcal N(0,\sigma^2)$ nếu phương sai hữu hạn. Tốc độ phụ thuộc độ bất đối xứng của dữ liệu.
- **Slutsky:** nếu $A_n$ hội tụ về phân phối của $A$ và $B_n$ hội tụ về hằng số $b\ne0$ thì $A_n/B_n$ hội tụ về phân phối của $A/b$.

## Martingale

Dãy $\Lambda_n$ là martingale nếu $E[\Lambda_{n+1}\mid\text{quá khứ}]=\Lambda_n$. Hai ví dụ cần nhớ:

- Số tiền của người chơi một trò công bằng.
- Tích các tỉ số hợp lý $\prod_i\frac{f_1(X_i)}{f_0(X_i)}$ khi dữ liệu sinh từ $f_0$, vì $E_{f_0}\big[\frac{f_1(X)}{f_0(X)}\big]=\int f_1=1$.

Dừng một martingale tại thời điểm bị chặn, dựa trên thông tin đã có, không làm thay đổi kỳ vọng.
