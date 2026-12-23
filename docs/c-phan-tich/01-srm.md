# C1. Lệch tỉ lệ mẫu (SRM)

!!! abstract "Mục tiêu bài học"
    - Phát hiện SRM bằng một phép kiểm định, và hiểu vì sao nhìn bằng mắt không đủ.
    - Giải thích vì sao lệch rất nhỏ về số người có thể đảo ngược kết luận.
    - Có quy trình tìm nguyên nhân.

!!! predict "Dự đoán trước khi đọc"
    Thí nghiệm chia 50:50. Nhóm A có 501 000 người, nhóm B có 498 000 người.

    1. Chênh 0.3% có đáng lo không?
    2. Nếu có, có thể sửa bằng cách bỏ ngẫu nhiên 3000 người ở nhóm A không?

## 1. Phát hiện

Nếu hệ thống chia đúng, số người ở hai nhóm chỉ lệch do ngẫu nhiên. Kiểm định $\chi^2$ so số quan sát $O_j$ với số kỳ vọng $E_j$: $\chi^2 = \sum_j(O_j-E_j)^2/E_j$.

!!! theorem "Mệnh đề C1.1 (SRM hai nhóm)"
    Với tổng $n$ người, tỉ lệ dự kiến $r$ cho B và tỉ lệ quan sát $\hat r$, thống kê $\chi^2$ bằng $z^2$ với

    $$
    z = \frac{\hat r-r}{\sqrt{r(1-r)/n}} .
    $$

    Vì vậy cùng một mức lệch tương đối sẽ càng đáng ngờ khi $n$ càng lớn.

??? proof "Chứng minh"
    $O_B-E_B = n(\hat r-r)$ và $O_A-E_A = -n(\hat r-r)$. Vậy

    $$
    \chi^2 = n^2(\hat r-r)^2\big(\frac1{nr}+\frac1{n(1-r)}\big) = \frac{n(\hat r-r)^2}{r(1-r)} = z^2.
    $$

    $\blacksquare$

```python
from abfound.stats import srm_p_value

print(srm_p_value([501_000, 498_000], [1, 1]))  # khoảng 0.003
print(srm_p_value([5_010, 4_980], [1, 1]))  # cùng tỉ lệ lệch, ít người hơn: khoảng 0.76
```

Vì SRM được kiểm tra cho mọi thí nghiệm, thường nhiều lần, nên dùng ngưỡng rất chặt để tránh báo động giả. Bài viết của Microsoft dùng $p<0.0005$. Theo ngưỡng này, ví dụ đầu bài **đáng nghi** nhưng chưa đủ để kết luận. Với 505 000 và 495 000 thì kết luận chắc chắn: $p$ nhỏ hơn $10^{-20}$.

## 2. Vì sao nghiêm trọng

SRM thường có nghĩa là có người **biến mất khỏi một nhóm nhiều hơn nhóm kia**. Người biến mất hiếm khi là người ngẫu nhiên.

!!! theorem "Mệnh đề C1.2 (chệch do mất người)"
    Hai phiên bản không khác nhau, trung bình chung là $\mu$. Nhóm B mất một tỉ lệ $q$ số người, và những người này có trung bình $\mu_L$. Khi đó chênh lệch quan sát có kỳ vọng xấp xỉ, với mẫu lớn,

    $$
    \frac{q}{1-q}\,(\mu-\mu_L) .
    $$

??? proof "Chứng minh"
    Trung bình của người còn lại trong B thỏa $\mu = (1-q)\mu_R+q\mu_L$, nên $\mu_R-\mu = \frac{q}{1-q}(\mu-\mu_L)$. Nhóm A có trung bình $\mu$. $\blacksquare$

Ví dụ: mất 1% số người, đều là người dùng tích cực với metric gấp 5 lần trung bình. Chệch là $0.0101\times(-4\mu)\approx-4\%$. Con số này lớn hơn hiệu ứng thật của phần lớn thí nghiệm.

Đó cũng là lý do **không thể sửa bằng cách bỏ bớt người ở nhóm kia**. Bỏ ngẫu nhiên không bù được cho việc mất có chọn lọc.

## 3. Tìm nguyên nhân

Bài viết của Microsoft xếp nguyên nhân theo giai đoạn: chia nhóm, thực thi, xử lý log và phân tích, cộng thêm lỗi do người chạy thí nghiệm.

| Giai đoạn | Ví dụ | Dấu hiệu |
|---|---|---|
| Chia nhóm | Hàm băm lỗi, tỉ lệ cấu hình sai | Lệch ngay từ đầu, ở mọi nhóm người |
| Thực thi | Phiên bản B chuyển hướng trang nên mất người trước khi ghi log | Lệch ở trình duyệt hoặc mạng chậm |
| Xử lý log | Bộ lọc bot loại nhầm người dùng tích cực | Người bị loại có hoạt động cao |
| Phân tích | Điều kiện chọn người chịu ảnh hưởng của phiên bản | Toàn bộ thí nghiệm cân bằng, nhóm được chọn thì lệch |

Các câu hỏi giúp khoanh vùng: có lệch ở mọi nhóm thiết bị không, lệch từ ngày đầu hay từ một ngày nhất định, và tập người trước khi lọc có lệch không.

## 4. Tại Big Tech

**Microsoft.** Bài viết của nhóm ExP cho biết khoảng 6% số A/B test tại đây có SRM. Cũng theo bài này, LinkedIn từng có khoảng 10% với loại phân tích chỉ tính người bị ảnh hưởng. Tại Microsoft, thí nghiệm phải qua bước kiểm tra SRM trước khi kết quả được đem ra phân tích.

Ví dụ của họ: trang MSN tăng số thẻ trong một băng chuyền ảnh từ 12 lên 16, và mức tương tác có vẻ giảm. Nguyên nhân là người dùng nhóm B tương tác nhiều tới mức bị bộ lọc bot loại khỏi dữ liệu. Sửa xong, kết quả **đổi dấu** thành tăng.

**Điều kiện để làm theo.** Gần như không có. Kiểm định này chỉ cần số người của từng nhóm.

**Với công ty nhỏ.** Đây là kiểm tra rẻ nhất và đáng làm nhất. Đặt nó ở dòng đầu mỗi báo cáo. Nếu trượt, không hiển thị kết quả metric.

## 5. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Lệch dưới 1% thì bỏ qua."** Tiêu chí đúng là so với sai số ngẫu nhiên, và sai số này rất nhỏ khi có nhiều người.
    - **"Tính theo tỉ lệ nên số người khác nhau không sao."** Số người khác nhau theo thiết kế thì không sao. Khác nhau ngoài thiết kế là dấu hiệu mất người có chọn lọc.
    - **"Qua kiểm tra SRM thì dữ liệu sạch."** Hai nhóm có thể mất cùng số người nhưng khác loại người. SRM bắt được một số lỗi, không bắt được tất cả.

## 6. Bài tập

1. **(Cơ bản)** Chia 10:90, tổng 200 000 người, nhóm nhỏ có 19 600. Có SRM không?
2. **(Trung bình)** Với chia đều và ngưỡng $p<0.0005$ ($|z|>3.48$), cần bao nhiêu người để mức lệch 50.5:49.5 bị phát hiện?
3. **(Trung bình)** Dùng Mệnh đề C1.2: mất 2% người có metric bằng một nửa trung bình. Chệch bao nhiêu, theo hướng nào?
4. **(Quyết định)** SRM có $p=10^{-6}$, metric chính tăng 5%. Quản lý nói "lệch có 0.4% thôi". Trả lời trong ba câu.

Kata đi kèm: `kata_4_srm`. Lời giải: [Phần C](../loi-giai/c.md).

Nguồn: [Microsoft ExP (2020)](https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/).
