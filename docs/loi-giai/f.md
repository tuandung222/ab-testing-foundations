# Lời giải phần F

## F1

**Bài 1.** Tỉ lệ là $2(1+4)=10$, nên cần khoảng 10 000 người.

**Bài 2.** Vị trí cao được nhấp nhiều hơn. Nếu A luôn chọn trước, A luôn sở hữu vị trí đầu và thắng nhờ vị trí, kể cả khi hai thuật toán tốt như nhau.

**Bài 3.** Kết quả gần $-0.141$:

```python
import numpy as np

rng = np.random.default_rng(0)
a, b, extra = rng.normal(size=(3, 1_000_000))
print(np.where(a > b, (a + extra) / 2, a).mean())
```

**Bài 4.** (a) Bandit: nhiều phương án, thời gian ngắn, sau sự kiện không cần ước lượng chính xác. (b) Interleaving để lọc nhanh, rồi A/B test vì cần biết tác động lên giữ chân. (c) A/B test trên người dùng mới, chạy đủ lâu để thấy tỉ lệ hủy. Bandit không hợp vì phản hồi trễ nhiều tháng, và việc giá thay đổi liên tục gây mất lòng tin.

## F2

**Bài 1.** $0.0002$ so với $\frac{0.16}{100}+\frac{0.04}{1000}=0.00164$. Cách thứ hai có phương sai gấp 8.2 lần với cùng chi phí.

**Bài 2.** $3/(0.9+0.7-1)=5$ điểm phần trăm. Tín hiệu còn 0.6 nên cỡ mẫu nhân khoảng $1/0.36=2.8$ lần.

**Bài 3.** Ba nhánh: (1) mô hình cũ, (2) mô hình cũ được làm chậm bằng mô hình mới, (3) mô hình mới. So 3 với 2 đo tác động của chất lượng ở cùng độ trễ. So 2 với 1 đo tác động của độ trễ. So 3 với 1 là quyết định triển khai thực tế. Nên hỏi ý kiến trước khi cố ý làm chậm sản phẩm, và giữ nhánh 2 nhỏ.

**Bài 4.** Tỉ lệ thích có liên quan tới giữ chân hoặc doanh thu không, và liên quan bao nhiêu? Chi phí tăng tuyệt đối trên mỗi người dùng là bao nhiêu, so với giá trị họ mang lại? Khoảng tin cậy của mức tăng 4%? Có thể chỉ dùng mô hình mới cho câu hỏi khó không? Độ trễ 1.5 giây có giảm được bằng cách hiển thị dần câu trả lời không? Nếu không trả lời được câu đầu, chưa nên triển khai toàn bộ.
