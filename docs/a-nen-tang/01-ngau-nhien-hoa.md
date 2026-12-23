# A1. Vì sao ngẫu nhiên hóa

!!! abstract "Mục tiêu bài học"
    - Định nghĩa được hiệu ứng nhân quả mà không dùng từ "gây ra".
    - Chứng minh hiệu trung bình hai nhóm là ước lượng không chệch khi chia ngẫu nhiên.
    - Chỉ ra được thành phần chệch khi so người tự chọn dùng tính năng với người không dùng.

!!! predict "Dự đoán trước khi đọc"
    Người bật tính năng "nhắc lịch học" có tỉ lệ hoàn thành khóa học 40%. Người không bật có tỉ lệ 15% (ví dụ giả định, số liệu chỉ để minh họa).

    1. Nếu bật tính năng này cho tất cả mọi người, tỉ lệ hoàn thành sẽ tăng bao nhiêu?
    2. Cần thêm dữ liệu gì để trả lời câu trên?

## 1. Hai kết quả tiềm năng

Với mỗi người dùng $i$, hãy tưởng tượng hai kết quả: $Y_i(1)$ nếu nhận phiên bản B, và $Y_i(0)$ nếu nhận phiên bản A. Hiệu ứng lên người đó là $\tau_i = Y_i(1)-Y_i(0)$. Mỗi người chỉ nhận một phiên bản nên ta chỉ thấy **một** trong hai con số. Không có lượng dữ liệu nào cho phép quan sát trực tiếp $\tau_i$.

Mục tiêu khiêm tốn hơn là hiệu ứng trung bình trên $N$ người trong thí nghiệm:

$$
\tau = \frac1N\sum_{i=1}^N\big(Y_i(1)-Y_i(0)\big).
$$

Cách viết này ngầm giả định kết quả của một người chỉ phụ thuộc phiên bản của chính họ. Giả định đó có tên SUTVA. Phần E xét trường hợp nó sai.

## 2. So sánh khi không ngẫu nhiên

Gọi $D_i=1$ nếu người $i$ tự bật tính năng. So hai nhóm tự nhiên cho ta điều gì?

!!! theorem "Mệnh đề A1.1 (phân rã chệch chọn lọc)"
    $$
    \underbrace{E[Y\mid D=1]-E[Y\mid D=0]}_{\text{chênh lệch quan sát}}
    = \underbrace{E[Y(1)-Y(0)\mid D=1]}_{\text{hiệu ứng lên người dùng tính năng}}
    + \underbrace{E[Y(0)\mid D=1]-E[Y(0)\mid D=0]}_{\text{chệch chọn lọc}} .
    $$

??? proof "Chứng minh"
    Vế trái bằng $E[Y(1)\mid D=1]-E[Y(0)\mid D=0]$. Cộng và trừ $E[Y(0)\mid D=1]$ rồi nhóm lại. $\blacksquare$

Số hạng thứ hai so hai nhóm người **trong điều kiện không ai dùng tính năng**. Người bật nhắc lịch thường đã chăm học hơn sẵn. Số hạng này dương dù tính năng vô dụng, và thu thập thêm dữ liệu cùng kiểu không làm nó nhỏ đi.

```python
import numpy as np

rng = np.random.default_rng(0)
diligence = rng.normal(size=200_000)
turned_on = diligence + rng.normal(size=200_000) > 1  # người chăm hay bật hơn
finished = diligence + rng.normal(size=200_000) > 0.8  # tính năng không có tác dụng
print(finished[turned_on].mean().round(2), finished[~turned_on].mean().round(2))
```

Hai tỉ lệ khác nhau rất xa dù hiệu ứng thật bằng 0.

## 3. Ngẫu nhiên hóa xóa số hạng chệch

!!! theorem "Định lý A1.2 (không chệch)"
    Chọn ngẫu nhiên đều $n_1$ trong $N$ người vào nhóm B, còn lại vào nhóm A. Với mọi bộ kết quả tiềm năng cố định, $E[\bar Y_B-\bar Y_A] = \tau$.

??? tip "Gợi ý"
    Các con số $Y_i(1), Y_i(0)$ là cố định. Chỉ có việc chia nhóm là ngẫu nhiên. Mỗi người vào nhóm B với xác suất $n_1/N$.

??? proof "Chứng minh"
    Đặt $D_i=1$ nếu người $i$ vào nhóm B. Khi đó $\bar Y_B = \frac1{n_1}\sum_iD_iY_i(1)$ và $E[D_i]=n_1/N$, nên $E[\bar Y_B] = \frac1N\sum_iY_i(1)$. Tương tự $E[\bar Y_A] = \frac1N\sum_iY_i(0)$. Trừ hai vế. $\blacksquare$

Chứng minh không dùng giả định nào về phân phối của $Y$, không cần mẫu lớn, và không cần biết yếu tố nào có thể gây nhiễu. Độ chăm học, tuổi, thiết bị, kể cả những biến chưa ai nghĩ tới, đều cân bằng **về kỳ vọng**.

Trong một lần chia cụ thể, hai nhóm vẫn có thể lệch do may rủi. Bài [A2](02-uoc-luong-sai-so.md) đo mức lệch đó.

## 4. Ngẫu nhiên hóa không trả lời được những gì

- **Người ngoài thí nghiệm.** $\tau$ là trung bình trên những người tham gia. Thử ở một nước không tự động đúng cho nước khác.
- **Thời điểm khác.** Hiệu ứng trong tuần khuyến mãi có thể khác tuần thường.
- **Từng cá nhân.** $\tau>0$ vẫn có thể đi kèm nhiều người bị ảnh hưởng xấu.
- **Vì sao.** Thí nghiệm cho biết phiên bản B thay đổi kết quả bao nhiêu, còn cơ chế cần thêm bằng chứng khác.

## 5. Tại Big Tech

**Booking.com.** Kaufman, Pitchforth và Vermeer mô tả cách công ty để các nhóm tự chạy thí nghiệm từ đầu tới cuối. Bốn điểm chính: một kho chung lưu mọi kết quả, cả thành công lẫn thất bại; thư viện code dùng chung, tách thí nghiệm khỏi logic nghiệp vụ; giám sát đường ống dữ liệu một cách minh bạch; và các lớp bảo vệ để người không chuyên thống kê khó làm sai.

**Điều kiện để làm theo.** Cần đủ lưu lượng để nhiều nhóm cùng chạy, và một nhóm chịu trách nhiệm giữ nền tảng đáng tin.

**Với công ty nhỏ.** Phần có giá trị nhất lại rẻ nhất: một bảng tính chung ghi giả thuyết, metric chính, ngày chạy, kết quả và quyết định của mọi thí nghiệm, kể cả thí nghiệm thua.

## 6. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Ngẫu nhiên hóa làm hai nhóm giống nhau."** Nó làm hai nhóm giống nhau về kỳ vọng. Mỗi lần chia vẫn có chênh lệch ngẫu nhiên, và sai số chuẩn đã tính tới điều đó.
    - **"So trước và sau khi ra mắt cũng được."** Mọi thứ khác cũng thay đổi theo thời gian: mùa vụ, quảng cáo, đối thủ. So trước và sau gộp tất cả vào hiệu ứng.
    - **"Dữ liệu lớn thay được ngẫu nhiên hóa."** Dữ liệu lớn thu nhỏ sai số ngẫu nhiên. Chệch chọn lọc ở Mệnh đề A1.1 giữ nguyên.

## 7. Bài tập

1. **(Cơ bản)** Có 4 người với $(Y(0),Y(1))$ là $(1,3),(2,2),(5,4),(0,3)$. Tính $\tau$. Liệt kê 6 cách chia 2 và 2, tính trung bình của $\bar Y_B-\bar Y_A$.
2. **(Trung bình)** Nhóm chia theo ngày đăng ký: ngày chẵn nhận B, ngày lẻ nhận A. Khi nào cách này vẫn không chệch? Nêu một tình huống làm nó chệch.
3. **(Quyết định)** Quản lý nói "người dùng gói cao cấp ở lại lâu gấp 3, vậy hãy tặng gói cao cấp cho mọi người". Dùng Mệnh đề A1.1 để chỉ ra lỗ hổng và đề xuất một thí nghiệm.

Lời giải: [Phần A](../loi-giai/a.md).

Nguồn: [Kaufman, Pitchforth, Vermeer (2017)](https://arxiv.org/abs/1710.08217).
