# D3. Nhiều so sánh và người thắng bị thổi phồng

!!! abstract "Mục tiêu bài học"
    - Chọn được giữa kiểm soát FWER và FDR theo hậu quả của sai lầm.
    - Tính được ước lượng bị thổi phồng bao nhiêu khi chỉ giữ kết quả thắng.
    - Biết ba cách sửa: lặp lại, co ước lượng, và holdout.

!!! predict "Dự đoán trước khi đọc"
    1. Thí nghiệm không có hiệu ứng, được cắt theo 20 nhóm người dùng. Xác suất có ít nhất một nhóm "có ý nghĩa" là bao nhiêu?
    2. Mười tính năng được triển khai trong quý, mỗi cái báo cáo tăng 1%. Tổng doanh thu tăng 10% phải không?

## 1. Nhiều phép so

Với 20 phép so độc lập ở mức 5%, xác suất có ít nhất một báo động giả là $1-0.95^{20}\approx64\%$. Hai mục tiêu kiểm soát thường dùng:

| | Kiểm soát | Cách làm | Hợp với |
|---|---|---|---|
| FWER | Xác suất có **ít nhất một** kết quả giả | Bonferroni: dùng $\alpha/m$ | Quyết định triển khai |
| FDR | **Tỉ lệ** kết quả giả trong các phát hiện | Benjamini-Hochberg | Tìm ý tưởng, xem xét nhiều nhóm con |

**Benjamini-Hochberg (BH).** Xếp $p_{(1)}\le\dots\le p_{(m)}$, tìm $k$ lớn nhất có $p_{(k)}\le kq/m$, bác bỏ $k$ giả thuyết đầu.

!!! theorem "Định lý D3.1 (BH kiểm soát FDR)"
    Nếu $m$ p-value độc lập và $m_0$ giả thuyết không là đúng (với p-value phân phối đều), thủ tục BH có FDR đúng bằng $\frac{m_0}{m}q\le q$.

??? tip "Gợi ý"
    Xét một giả thuyết đúng $i$. Khi nó bị bác bỏ, số lượng bác bỏ $R$ không đổi nếu thay $p_i$ bằng 0.

??? proof "Chứng minh"
    Gọi $R$ là số bác bỏ. FDR $=\sum_{i\in H_0}E\big[\frac{\mathbb 1(p_i\le qR/m)}{R}\big]$, quy ước $0/0=0$. Gọi $R_i$ là số bác bỏ khi thay $p_i$ bằng 0. Nếu giả thuyết $i$ bị bác bỏ thì $R=R_i$, và ngược lại, $i$ bị bác bỏ khi và chỉ khi $p_i\le qR_i/m$. $R_i$ chỉ phụ thuộc các p-value khác nên độc lập với $p_i$. Do đó mỗi số hạng bằng

    $$
    E\Big[\frac{P(p_i\le qR_i/m\mid R_i)}{R_i}\Big] = E\Big[\frac{qR_i/m}{R_i}\Big] = \frac qm .
    $$

    Cộng $m_0$ số hạng. $\blacksquare$

## 2. Nhóm con

Câu chuyện quen thuộc: tổng thể không có gì, nhưng "người dùng Android ở miền Trung tăng 12%". Ba câu hỏi trước khi tin:

1. Nhóm này được nêu **trước** khi xem dữ liệu không?
2. Bao nhiêu nhóm đã được xem? Tính cả những nhóm không được nhắc tới.
3. **Khác biệt giữa hai nhóm** có ý nghĩa không? Android có ý nghĩa còn iOS thì không, chưa có nghĩa là hai nền tảng khác nhau.

Kết quả ở nhóm con nên được xem là giả thuyết cho thí nghiệm tiếp theo.

## 3. Người thắng bị thổi phồng

Triển khai những gì có ý nghĩa là chọn những lần nhiễu và hiệu ứng cùng chiều.

!!! theorem "Mệnh đề D3.2 (ước lượng sau chọn lọc)"
    Nếu $\hat\tau\sim\mathcal N(\tau,s^2)$ và chỉ giữ kết quả khi $\hat\tau>c$, thì

    $$
    E[\hat\tau\mid\hat\tau>c] = \tau+s\,\frac{\varphi(a)}{1-\Phi(a)},\qquad a=\frac{c-\tau}{s} .
    $$

    Phần cộng thêm luôn dương.

??? proof "Chứng minh"
    Đặt $\hat\tau=\tau+sZ$. Điều kiện trở thành $Z>a$, và

    $$
    E[Z\mid Z>a] = \frac{1}{1-\Phi(a)}\int_a^\infty z\varphi(z)dz = \frac{\varphi(a)}{1-\Phi(a)}
    $$

    vì $\varphi'(z)=-z\varphi(z)$. $\blacksquare$

| Lực kiểm định | 10% | 20% | 50% | 80% |
|---|---:|---:|---:|---:|
| Ước lượng trung bình khi thắng, so với hiệu ứng thật | 3.6 lần | 2.3 lần | 1.4 lần | 1.1 lần |

Đây là lý do cộng dồn kết quả các thí nghiệm thắng trong quý thường lớn hơn mức tăng thật của doanh thu.

## 4. Sửa ước lượng

!!! theorem "Mệnh đề D3.3 (co về trung bình)"
    Nếu hiệu ứng thật của các ý tưởng theo $\mathcal N(0,\omega^2)$ và $\hat\tau\mid\tau\sim\mathcal N(\tau,s^2)$ thì

    $$
    E[\tau\mid\hat\tau] = \frac{\omega^2}{\omega^2+s^2}\,\hat\tau ,
    $$

    và đẳng thức này vẫn đúng khi chỉ xét các thí nghiệm có $\hat\tau>c$.

??? proof "Chứng minh"
    $(\tau,\hat\tau)$ có phân phối chuẩn hai chiều với $\mathrm{Cov}(\tau,\hat\tau)=\omega^2$, $\mathrm{Var}(\hat\tau)=\omega^2+s^2$, cho công thức kỳ vọng có điều kiện. Việc chọn chỉ phụ thuộc $\hat\tau$, nên khi đã biết $\hat\tau$ thì điều kiện chọn không cho thêm thông tin. $\blacksquare$

```python
import numpy as np
from abfound.stats import shrink

rng = np.random.default_rng(0)
true = rng.normal(0, 0.5, 200_000)  # hiệu ứng thật của nhiều ý tưởng, đơn vị %
observed = true + rng.normal(0, 0.6, true.size)
won = observed > 1.96 * 0.6
print("ước lượng trung bình của kết quả thắng:", observed[won].mean().round(2))
print("hiệu ứng thật trung bình              :", true[won].mean().round(2))
print("sau khi co                            :", shrink(observed[won], 0.6, 0.5).mean().round(2))
```

$\omega$ ước lượng được từ kho thí nghiệm cũ: phương sai của các ước lượng trừ đi trung bình của $s^2$. Đây là một lý do nữa để lưu mọi kết quả.

Hai cách khác không cần giả định phân phối:

- **Lặp lại** thí nghiệm thắng và chỉ báo cáo con số của lần lặp.
- **Holdout:** giữ khoảng 5% người dùng không nhận bất kỳ tính năng nào trong quý, rồi so với phần còn lại. Cách này đo trực tiếp tổng tác động.

## 5. Tại Big Tech

**Airbnb.** Lee và Shen viết về chệch do chọn lọc: hiệu ứng quan sát của các thí nghiệm được chọn có xu hướng lớn hơn hiệu ứng thật. Họ đề xuất cách hiệu chỉnh cho **tổng** tác động của các tính năng đã triển khai, và công bố phương pháp tại KDD 2018.

**Microsoft.** Deng, Li, Lu và Ramamurthy (KDD 2021) phân tích cùng vấn đề và thử các phương pháp hiệu chỉnh, trong đó có hướng học phân phối hiệu ứng từ kho thí nghiệm, cùng ý tưởng với Mệnh đề D3.3 nhưng dùng tiên nghiệm linh hoạt hơn.

**Điều kiện để làm theo.** Cần kho thí nghiệm đủ lớn và không thiếu các kết quả thua.

**Với công ty nhỏ.** Khi báo cáo tổng tác động của quý, ghi rõ con số chưa hiệu chỉnh. Nếu có thể, giữ một nhóm holdout nhỏ.

## 6. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Chỉ cần chỉnh cho nhiều phép so khi có nhiều phiên bản."** Nhiều metric, nhiều nhóm con, nhiều cách lọc dữ liệu đều là nhiều phép so.
    - **"Khoảng tin cậy 95% của kết quả thắng chứa hiệu ứng thật 95% số lần."** Đúng khi tính trên mọi thí nghiệm. Trong các thí nghiệm đã chọn, tỉ lệ này thấp hơn.
    - **"Không chỉnh thì nhiều phát hiện hơn, có lợi hơn."** Phần thêm vào có tỉ lệ giả cao hơn hẳn, nhất là khi ít ý tưởng có tác dụng.

## 7. Bài tập

1. **(Cơ bản)** Các p-value: 0.001, 0.012, 0.021, 0.045, 0.3. Áp dụng Bonferroni và BH ở mức 5%.
2. **(Trung bình)** Android tăng $2\%\pm0.8\%$ (SE), iOS tăng $1\%\pm0.8\%$. Có bằng chứng hai nền tảng khác nhau không?
3. **(Trung bình)** Chứng minh khi $\tau=0$ và $c=1.96s$, ước lượng trung bình của kết quả thắng khoảng $2.34s$.
4. **(Quyết định)** Báo cáo quý cộng 12 kết quả thắng thành +9% doanh thu. Tài chính chỉ thấy +4%. Soạn ba giả thuyết và cách kiểm tra từng cái.

Lời giải: [Phần D](../loi-giai/d.md).

Nguồn: [Airbnb Tech Blog](https://medium.com/airbnb-engineering/selection-bias-in-online-experimentation-c3d67795cceb), [Deng và cộng sự (2021)](https://arxiv.org/abs/1910.03788).
