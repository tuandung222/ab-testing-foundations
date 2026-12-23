# F2. A/B test cho sản phẩm AI

!!! abstract "Mục tiêu bài học"
    - Lập được chuỗi đánh giá từ offline tới online cho một tính năng dùng LLM.
    - Phân bổ được ngân sách đánh giá giữa số câu hỏi và số lần sinh lại.
    - Biết bộ chấm tự động có lỗi thì làm sai kết quả ra sao.

!!! predict "Dự đoán trước khi đọc"
    Bạn có ngân sách chấm 1000 câu trả lời để so hai prompt.

    1. Nên dùng 1000 câu hỏi, mỗi câu sinh một lần, hay 100 câu hỏi, mỗi câu sinh 10 lần?
    2. Bộ chấm bằng LLM đúng 80% số lần, ở cả câu tốt lẫn câu xấu. Chênh lệch thật là 10 điểm phần trăm. Bộ chấm sẽ cho thấy chênh lệch bao nhiêu?

## 1. Điểm khác so với tính năng thường

| Đặc điểm | Hệ quả cho thí nghiệm |
|---|---|
| Cùng đầu vào có thể ra đầu ra khác nhau | Thêm một nguồn nhiễu |
| Chất lượng khó đo bằng một con số | Cần nhiều metric và người chấm |
| Mỗi lượt gọi tốn tiền và thời gian | Chi phí, độ trễ là metric bảo vệ bắt buộc |
| Nhà cung cấp có thể đổi mô hình | Phải cố định phiên bản trong lúc thử |
| Người dùng thay đổi cách hỏi theo thời gian | Hiệu ứng học dần (bài [E3](../e-gia-dinh-vo/03-dai-han.md)) |

Độ trễ là yếu tố gây nhiễu hay bị bỏ quên. Mô hình tốt hơn nhưng chậm hơn hai giây có thể thua online. Muốn biết chất lượng hay tốc độ gây ra kết quả, cần thêm một nhánh: mô hình cũ được làm chậm bằng mô hình mới.

## 2. Đánh giá offline

!!! theorem "Mệnh đề F2.1 (nhiều câu hỏi hay nhiều lần sinh)"
    Điểm của lần sinh $j$ trên câu hỏi $i$ là $\mu+p_i+g_{ij}$, với $\mathrm{Var}(p)=\sigma_p^2$ (khác biệt giữa câu hỏi) và $\mathrm{Var}(g)=\sigma_g^2$ (ngẫu nhiên khi sinh). Với $n$ câu hỏi và $k$ lần sinh mỗi câu, phương sai của điểm trung bình là

    $$
    \frac{\sigma_p^2}{n}+\frac{\sigma_g^2}{nk} .
    $$

    Với tổng số lượt chấm $nk$ cố định, $k=1$ cho phương sai nhỏ nhất.

??? proof "Chứng minh"
    Trung bình bằng $\mu+\frac1n\sum_ip_i+\frac1{nk}\sum_{ij}g_{ij}$, các thành phần độc lập. Khi $nk=M$ cố định, số hạng sau là $\sigma_g^2/M$, còn số hạng đầu là $k\sigma_p^2/M$, tăng theo $k$. $\blacksquare$

Vậy nên ưu tiên **nhiều câu hỏi khác nhau**. Sinh lại nhiều lần có ích khi câu hỏi khan hiếm, hoặc khi cần đo chính độ ổn định của mô hình.

**Khi so hai prompt**, chạy cả hai trên cùng bộ câu hỏi để triệt tiêu độ khó chung $p_i$, đúng ý tưởng của Mệnh đề F1.1. Nhưng vẫn còn một nguồn khác biệt giữa câu hỏi: prompt mới có thể giúp nhiều ở câu này và gây hại ở câu kia. Áp dụng Mệnh đề F2.1 cho **hiệu điểm** trên từng câu, với $\sigma_q^2$ là phương sai của mức cải thiện giữa các câu hỏi, phương sai của chênh lệch là

$$
\frac{\sigma_q^2}{n}+\frac{2\sigma_g^2}{nk} .
$$

Kết luận giữ nguyên: 1000 câu hỏi, mỗi câu sinh một lần, tốt hơn 100 câu × 10 lần. Hai cách chỉ ngang nhau khi mọi câu hỏi được cải thiện như nhau.

!!! theorem "Mệnh đề F2.2 (bộ chấm có lỗi)"
    Bộ chấm nhận đúng câu tốt với xác suất $s$ (độ nhạy) và nhận đúng câu xấu với xác suất $c$ (độ đặc hiệu), như nhau ở hai phiên bản. Nếu chênh lệch thật về tỉ lệ câu tốt là $\Delta$ thì chênh lệch đo được là

    $$
    (s+c-1)\,\Delta .
    $$

??? proof "Chứng minh"
    Với tỉ lệ câu tốt $\pi$, tỉ lệ được chấm tốt là

    $$
    \pi s+(1-\pi)(1-c) = (1-c)+\pi(s+c-1).
    $$

    Trừ hai phiên bản, hằng số triệt tiêu. $\blacksquare$

Với $s=c=0.8$, chênh lệch 10 điểm chỉ còn 6 điểm, nên cần khoảng gấp ba số mẫu. Nguy hiểm hơn là khi $s$ và $c$ **khác nhau giữa hai phiên bản**, chẳng hạn bộ chấm ưu ái câu trả lời dài. Khi đó hai phiên bản chất lượng như nhau vẫn cho chênh lệch. Cách kiểm tra: cho người chấm một mẫu ngẫu nhiên của **từng** phiên bản, rồi so $s$ và $c$.

```python
import numpy as np

rng = np.random.default_rng(0)
n = 200_000


def judged(quality, s, c):
    good = rng.random(n) < quality
    return np.where(good, rng.random(n) < s, rng.random(n) > c).mean()


print(
    "lỗi như nhau, chất lượng khác 10 điểm:",
    round(judged(0.7, 0.8, 0.8) - judged(0.6, 0.8, 0.8), 3),
)
print(
    "chất lượng bằng nhau, chấm thiên vị  :",
    round(judged(0.6, 0.9, 0.7) - judged(0.6, 0.8, 0.8), 3),
)
```

## 3. Từ offline tới online

| Bước | Câu hỏi | Điều kiện qua bước |
|---|---|---|
| 1. Bộ kiểm tra cố định | Có lỗi nghiêm trọng không | Không có lỗi an toàn, không kém bản cũ |
| 2. Chạy ngầm | Độ trễ, chi phí, tỉ lệ lỗi trên lưu lượng thật | Nằm trong ngân sách |
| 3. Mở cho ít người | Có sự cố không | Metric bảo vệ ổn định |
| 4. A/B test | Có giúp người dùng không | Theo luật ở bài [B1](../b-thiet-ke/01-metric.md) |

Sau vài thí nghiệm, so kết quả bước 1 với bước 4. Nếu điểm offline không dự báo được kết quả online thì bộ kiểm tra cần được sửa. Đây chính là bài toán metric thay thế ở Mệnh đề E3.2.

**Metric online nên có:** tỉ lệ hoàn thành công việc, tỉ lệ người dùng chấp nhận hoặc sửa câu trả lời, tỉ lệ hỏi lại, tỉ lệ quay lại, chi phí mỗi lượt, thời gian tới ký tự đầu tiên. Số tin nhắn mỗi người rất dễ hiểu lầm: nhiều tin nhắn hơn có thể vì người dùng phải hỏi lại.

## 4. Tại Big Tech

**Microsoft.** Bài viết năm 2023 của nhóm ExP về đo lường tính năng LLM chia metric thành bốn nhóm: mức sử dụng GPU và token, an toàn, hiệu năng, và giá trị cho người dùng. Họ nêu các kiểu thí nghiệm theo từng giai đoạn. *Dark mode* tải tính năng mà không hiển thị, để kiểm tra hiệu năng. *0-1* so có tính năng với không có. *Shadow* chạy cả hai luồng cho cùng người dùng nhưng chỉ hiển thị bản cũ, nên không đo được phản ứng của người dùng. *1-N* là các A/B test thông thường để cải tiến dần.

**Chatbot Arena.** Đây là một nền tảng nghiên cứu mở, không phải A/B test sản phẩm. Người dùng so hai câu trả lời ẩn danh, và nhóm tác giả xếp hạng mô hình bằng mô hình Bradley-Terry. Paper năm 2024 báo cáo hơn 240 000 lượt bình chọn. Ý tưởng so theo cặp gần với interleaving ở bài [F1](01-xep-hang-bandit.md).

**Với công ty nhỏ.** Bắt đầu với 100 tới 200 câu hỏi thật, được người chấm, so theo cặp giữa hai phiên bản. Ghi lại phiên bản mô hình, prompt và tham số cho mỗi lần chạy. Chỉ mở A/B test khi bước này cho thấy khác biệt đủ lớn.

## 5. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Điểm benchmark cao hơn nên triển khai."** Benchmark đo tác vụ khác, trên người dùng khác.
    - **"Đặt temperature bằng 0 là hết ngẫu nhiên."** Nhiều hệ thống vẫn cho kết quả khác nhau giữa các lần gọi. Khác biệt giữa câu hỏi thì luôn còn đó.
    - **"LLM chấm được nên không cần người."** Cần người để ước lượng $s$ và $c$ của bộ chấm, cho từng phiên bản.

## 6. Bài tập

1. **(Cơ bản)** $\sigma_p^2=0.16$, $\sigma_g^2=0.04$. So phương sai của 1000 câu × 1 lần với 100 câu × 10 lần.
2. **(Trung bình)** Bộ chấm có $s=0.9$, $c=0.7$ và cho chênh lệch 3 điểm. Ước lượng chênh lệch thật. Cỡ mẫu cần nhân bao nhiêu so với bộ chấm hoàn hảo, nếu phương sai coi như không đổi?
3. **(Trung bình)** Thiết kế ba nhánh để tách tác động của chất lượng và độ trễ. Phép so nào trả lời câu nào?
4. **(Quyết định)** Mô hình mới tăng 4% tỉ lệ thích, tăng chi phí gấp 3, chậm hơn 1.5 giây. Bạn cần biết gì để quyết định?

Lời giải: [Phần F](../loi-giai/f.md).

Nguồn: [Microsoft ExP (2023)](https://www.microsoft.com/en-us/research/articles/how-to-evaluate-llms-a-complete-metric-framework/), [Chiang và cộng sự (2024)](https://arxiv.org/abs/2403.04132).
