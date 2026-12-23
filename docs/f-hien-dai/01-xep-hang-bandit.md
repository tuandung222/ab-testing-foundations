# F1. Xếp hạng, gợi ý và bandit

!!! abstract "Mục tiêu bài học"
    - Giải thích vì sao interleaving nhạy hơn A/B test nhiều lần, và nó không đo được gì.
    - Biết khi nào bandit phù hợp, khi nào nó làm việc suy luận khó hơn.

!!! predict "Dự đoán trước khi đọc"
    1. Muốn biết thuật toán xếp hạng nào tốt hơn, có cách nào để **mỗi người dùng** tự so hai thuật toán không?
    2. Bandit dồn lưu lượng về nhánh đang thắng. Trung bình quan sát của nhánh thua sẽ cao hơn, thấp hơn hay đúng bằng giá trị thật?

## 1. Interleaving

A/B test cho nhóm A xem danh sách A, nhóm B xem danh sách B. Phần lớn nhiễu đến từ khác biệt giữa người với người. **Interleaving** trộn hai danh sách thành một, và xem người dùng chọn kết quả của thuật toán nào.

*Team draft*: giống chia đội đá bóng. Mỗi lượt tung đồng xu xem ai chọn trước, rồi mỗi thuật toán lấy kết quả tốt nhất chưa có trong danh sách. Lượt nhấp được tính cho đội sở hữu kết quả đó.

```python
import numpy as np
from abfound.ranking import team_draft

rng = np.random.default_rng(0)
merged, team = team_draft(rng, list("abcde"), list("cadxy"), k=6)
print(list(zip(merged, team)))
```

!!! theorem "Mệnh đề F1.1 (lợi ích của so sánh trong cùng người)"
    Kết quả của người $i$ với thuật toán $w$ là $\mu_w+u_i+\varepsilon_{iw}$, với $\mathrm{Var}(u)=\sigma_u^2$, $\mathrm{Var}(\varepsilon)=\sigma_e^2$. Với tổng $N$ người, A/B chia đều có phương sai $\frac{4(\sigma_u^2+\sigma_e^2)}{N}$, còn so sánh trong cùng người có phương sai $\frac{2\sigma_e^2}{N}$. Tỉ lệ là

    $$
    2\Big(1+\frac{\sigma_u^2}{\sigma_e^2}\Big).
    $$

??? proof "Chứng minh"
    A/B: mỗi nhóm $N/2$ người, phương sai của hiệu là $2\cdot\frac{\sigma_u^2+\sigma_e^2}{N/2}$. Trong cùng người: hiệu của người $i$ là $\mu_1-\mu_0+\varepsilon_{i1}-\varepsilon_{i0}$, $u_i$ bị triệt tiêu, phương sai $2\sigma_e^2$, chia cho $N$. $\blacksquare$

Nếu khác biệt giữa người lớn gấp 9 lần nhiễu trong mỗi người, lợi ích là 20 lần. Mô hình này đơn giản hơn interleaving thật, nhưng chỉ ra đúng nguồn của độ nhạy.

**Interleaving không đo được:** doanh thu hay giữ chân khi triển khai, tác động của giao diện, và độ lớn của hiệu ứng theo đơn vị kinh doanh. Nó trả lời "người dùng thích danh sách nào hơn". Vì vậy quy trình phổ biến gồm hai bước: interleaving để lọc nhiều ứng viên, rồi A/B test cho vài ứng viên tốt nhất.

## 2. Bandit

Bandit vừa học vừa dồn lưu lượng về nhánh tốt, để giảm thiệt hại trong lúc thử. *Thompson sampling*: giữ một phân phối niềm tin cho từng nhánh, mỗi lượt rút một mẫu từ mỗi phân phối và chọn nhánh có mẫu cao nhất.

```python
import numpy as np
from abfound.ranking import thompson

rng = np.random.default_rng(0)
rates = [0.05, 0.05, 0.08]
runs = [thompson(rng, rates, steps=2000) for _ in range(300)]
share = np.mean([pulls / 2000 for _, pulls in runs], axis=0)
means = np.nanmean([wins / np.where(pulls > 0, pulls, np.nan) for wins, pulls in runs], axis=0)
print("tỉ lệ lưu lượng     :", share.round(2))
print("trung bình quan sát :", means.round(3), "| thật:", rates)
```

Hai nhánh kém bị ước lượng thấp hơn giá trị thật.

!!! theorem "Mệnh đề F1.2 (chệch do lấy mẫu thích nghi)"
    Hai nhánh có cùng phân phối $\mathcal N(\mu,\sigma^2)$. Lấy một mẫu từ mỗi nhánh, rồi lấy thêm một mẫu từ nhánh đang dẫn trước. Trung bình mẫu của mỗi nhánh có kỳ vọng

    $$
    \mu-\frac{\sigma}{4\sqrt\pi}\approx\mu-0.14\,\sigma .
    $$

??? tip "Gợi ý"
    Nhánh có mẫu đầu cao thì được kéo về $\mu$ bởi mẫu thứ hai. Nhánh có mẫu đầu thấp thì đứng yên ở mức thấp.

??? proof "Chứng minh"
    Đặt mẫu đầu là $\mu+\sigma Z$ và $\mu+\sigma Z'$. Nếu $Z>Z'$, trung bình nhánh một là $\mu+\frac\sigma2(Z+Z_2)$, ngược lại là $\mu+\sigma Z$. Vì $Z_2$ độc lập và có kỳ vọng 0, kỳ vọng bằng $\mu+\sigma E[Z]-\frac\sigma2E[Z\,\mathbb 1(Z>Z')]$. Do

    $$
    E[Z\,\mathbb1(Z>Z')] = E[Z\Phi(Z)] = E[\varphi(Z)] = \frac{1}{2\sqrt\pi}
    $$

    (tích phân từng phần), ta được kết quả. $\blacksquare$

| | A/B test | Bandit |
|---|---|---|
| Mục tiêu | Ước lượng hiệu ứng để quyết định | Tối đa kết quả trong lúc chạy |
| Hợp khi | Quyết định lâu dài, cần hiểu lý do | Nhiều phương án, vòng đời ngắn, phản hồi nhanh |
| Ví dụ | Thiết kế lại trang thanh toán | Tiêu đề bài báo, biểu ngữ khuyến mãi |
| Khó khăn | Mất kết quả ở nhánh kém | Ước lượng chệch, kém khi phản hồi trễ hoặc môi trường đổi |

## 3. Tại Big Tech

**Airbnb.** Zhang và cộng sự (KDD 2025) dùng interleaving và đánh giá phản thực tế cho xếp hạng tìm kiếm. Interleaving của họ nhạy hơn A/B khoảng 50 lần với chuyển đổi, và phương pháp phản thực tế nhạy hơn tới 100 lần, tùy metric. Trong 29 cặp được so, interleaving cùng chiều với A/B ở 82% trường hợp. Họ dùng các phương pháp này để chọn ứng viên cho A/B test.

**Điều kiện để làm theo.** Hai thuật toán trả về danh sách có thể trộn, và phản hồi gắn được với từng kết quả.

**Với công ty nhỏ.** Interleaving đặc biệt có giá trị khi ít người dùng. Nếu có công cụ tìm kiếm hoặc gợi ý, đây là một trong số ít cách so thuật toán với vài nghìn lượt.

## 4. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Bandit là A/B test phiên bản tốt hơn."** Hai công cụ phục vụ hai mục tiêu khác nhau.
    - **"Interleaving thắng thì doanh thu sẽ tăng."** 82% cùng chiều nghĩa là vẫn có gần một phần năm số cặp ngược chiều.
    - **"Lấy dữ liệu bandit ra chạy kiểm định t."** Lấy mẫu thích nghi làm trung bình chệch. Cần phương pháp hiệu chỉnh, hoặc giữ một phần lưu lượng chia đều.

## 5. Bài tập

1. **(Cơ bản)** $\sigma_u^2=4$, $\sigma_e^2=1$. A/B cần 100 000 người, so sánh trong cùng người cần bao nhiêu?
2. **(Trung bình)** Vì sao team draft phải tung đồng xu ở mỗi lượt? Chuyện gì xảy ra nếu A luôn chọn trước?
3. **(Trung bình)** Kiểm tra Mệnh đề F1.2 bằng mô phỏng.
4. **(Quyết định)** Chọn A/B, interleaving hay bandit: (a) 30 mẫu tiêu đề thông báo cho sự kiện cuối tuần; (b) mô hình gợi ý mới; (c) tăng giá gói tháng.

Lời giải: [Phần F](../loi-giai/f.md).

Nguồn: [Zhang và cộng sự (2025)](https://arxiv.org/abs/2508.00751).
