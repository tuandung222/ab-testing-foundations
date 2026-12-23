# B3. Chia nhóm và chạy song song

!!! abstract "Mục tiêu bài học"
    - Chọn được đơn vị chia nhóm và chỉ ra hậu quả khi chọn sai.
    - Hiểu cách dùng hàm băm để chia nhóm ổn định mà không cần lưu trữ.
    - Chứng minh vì sao nhiều thí nghiệm có thể chạy cùng lúc trên cùng người dùng.

!!! predict "Dự đoán trước khi đọc"
    Công ty chạy 50 thí nghiệm cùng lúc trên cùng một nhóm người dùng.

    1. Kết quả của các thí nghiệm có làm hỏng lẫn nhau không?
    2. Khi nào thì hai thí nghiệm **bắt buộc** phải tách người dùng?

## 1. Đơn vị chia nhóm

| Đơn vị | Hợp với | Rủi ro |
|---|---|---|
| Tài khoản | Hầu hết thay đổi giao diện, tính năng | Bỏ qua người chưa đăng nhập |
| Thiết bị, cookie | Trang cho khách | Một người có thể thấy cả hai phiên bản |
| Phiên truy cập, lượt xem | Thay đổi người dùng không nhận ra | Trải nghiệm thay đổi liên tục, không đo được giữ chân |
| Nhóm, thành phố, khung giờ | Khi người dùng ảnh hưởng nhau (phần E) | Ít đơn vị nên lực kiểm định thấp |

Hai nguyên tắc: người dùng không nên thấy phiên bản nhảy qua lại, và **đơn vị phân tích không được nhỏ hơn đơn vị chia nhóm** nếu chưa chỉnh sai số (bài [C2](../c-phan-tich/02-metric-ti-le.md)).

## 2. Chia bằng hàm băm

Hàm băm biến `tên lớp + mã người dùng` thành một số trông như ngẫu nhiên. Lấy phần dư theo 1000 được một ô từ 0 đến 999. Ô 0 đến 499 nhận B, còn lại nhận A.

```python
from abfound.design import variant

people = [f"user-{i}" for i in range(20_000)]
print("cùng người, luôn cùng nhóm:", {variant("user-7", "thanh-toan") for _ in range(5)})
table = {}
for u in people:
    key = variant(u, "thanh-toan"), variant(u, "tim-kiem")
    table[key] = table.get(key, 0) + 1
print(table)  # bốn tổ hợp xấp xỉ bằng nhau
```

Cách này không cần cơ sở dữ liệu, và máy chủ nào cũng cho cùng câu trả lời. Tên lớp đóng vai trò muối (*salt*): đổi tên thì có cách chia mới, độc lập với cách cũ.

**Lỗi hay gặp:** dùng cùng một muối cho mọi thí nghiệm. Khi đó nhóm B của thí nghiệm trước cũng chính là nhóm B của thí nghiệm sau, và ảnh hưởng còn sót lại bị tính cho thí nghiệm mới.

## 3. Chạy nhiều thí nghiệm cùng lúc

Hai thí nghiệm $D$ và $G$ chia độc lập trên cùng người dùng. Kết quả tiềm năng nay phụ thuộc cả hai: $Y_i(d,g)$.

!!! theorem "Định lý B3.1 (các lớp độc lập)"
    Nếu $D$ và $G$ được chia độc lập và $P(G=1)=r$, thì chênh lệch giữa hai nhóm của $D$ có kỳ vọng

    $$
    \tau_D = (1-r)\,\overline{\big(Y(1,0)-Y(0,0)\big)}+r\,\overline{\big(Y(1,1)-Y(0,1)\big)} .
    $$

    Nếu hai thí nghiệm không tương tác, $\tau_D$ đúng bằng hiệu ứng của $D$ khi chạy một mình.

??? tip "Gợi ý"
    Vì chia độc lập, tỉ lệ người có $G=1$ trong nhóm $D=1$ và nhóm $D=0$ đều có kỳ vọng $r$.

??? proof "Chứng minh"
    Theo Định lý A1.2, trung bình nhóm $D=d$ ước lượng không chệch trung bình của $Y_i(d,G_i)$. Lấy kỳ vọng theo $G$ độc lập với $D$: $E_G[Y_i(d,G_i)] = (1-r)Y_i(d,0)+rY_i(d,1)$. Trừ hai trường hợp $d=1$ và $d=0$. Không tương tác nghĩa là $Y_i(1,g)-Y_i(0,g)$ không phụ thuộc $g$, khi đó hai số hạng bằng nhau. $\blacksquare$

Vậy các thí nghiệm khác không làm chệch kết quả, chúng chỉ góp thêm một phần phương sai. Nếu có tương tác thì $\tau_D$ vẫn có nghĩa: đó là hiệu ứng trung bình trong môi trường hiện tại, nơi thí nghiệm kia đang chạy.

**Bắt buộc phải tách** khi tổ hợp hai phiên bản tạo ra trải nghiệm hỏng. Ví dụ trong paper của Google: một thí nghiệm đổi màu nền sang xanh, một thí nghiệm khác đổi màu chữ sang xanh. Ai nhận cả hai sẽ không đọc được gì.

## 4. Ai được tính vào phân tích

Chỉ nên tính người **có cơ hội thấy khác biệt**, và điều kiện đó phải được xét giống nhau ở hai nhóm. Với thay đổi ở trang thanh toán, đánh dấu người dùng khi họ tới trang thanh toán, ở cả A lẫn B.

Không dùng điều kiện chịu ảnh hưởng của phiên bản. Ví dụ, "chỉ tính người đã nhấp nút mới" loại bỏ nhóm A, và chọn ra những người vốn quan tâm trong nhóm B. Đây là chệch chọn lọc quay lại qua cửa sau.

## 5. Tại Big Tech

**Google.** Tang, Agarwal, O'Brien và Meyer (KDD 2010) mô tả hạ tầng gồm ba khái niệm: **miền** là một phần lưu lượng, **lớp** là một tập tham số của hệ thống, và **thí nghiệm** là một phần lưu lượng trong lớp có tham số được đổi giá trị. Mỗi tham số chỉ thuộc một lớp thí nghiệm trong một miền. Hai thí nghiệm cùng đổi một tham số vì vậy nằm cùng lớp và không trùng người dùng. Hai thí nghiệm khác lớp chạy chồng lên nhau. Họ cho biết cách thử mọi tổ hợp tham số không thực tế, vì hệ thống có hàng nghìn tham số và không phải tổ hợp nào cũng hợp lệ.

**Điều kiện để làm theo.** Hệ thống phải được điều khiển bằng tham số, và phải có người quyết định tham số nào thuộc lớp nào.

**Với công ty nhỏ.** Bắt đầu với ba lớp như giao diện, thuật toán và giá. Mỗi lớp chỉ chạy một thí nghiệm tại một vị trí. Như vậy đã đủ chạy song song an toàn trong phần lớn trường hợp.

## 6. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Mỗi lúc chỉ được chạy một thí nghiệm."** Theo Định lý B3.1, điều này không cần thiết khi các thí nghiệm được chia độc lập và không xung đột.
    - **"Dùng số cuối của mã người dùng để chia là đủ ngẫu nhiên."** Mã có thể tăng theo thời gian đăng ký hoặc mang ý nghĩa khác, và mọi thí nghiệm sẽ dùng chung cách chia.
    - **"Đổi tỉ lệ từ 10% lên 50% giữa chừng rồi gộp dữ liệu."** Người vào sớm và vào muộn khác nhau. Gộp thô làm hai nhóm có cơ cấu ngày khác nhau. Hãy phân tích theo từng giai đoạn.

## 7. Bài tập

1. **(Cơ bản)** Chọn đơn vị chia nhóm cho: (a) đổi thuật toán gợi ý phim; (b) nén ảnh mạnh hơn; (c) tính năng gọi nhóm.
2. **(Trung bình)** Thứ Sáu chia 1:99, thứ Bảy chia 50:50. Tỉ lệ mua thứ Sáu 2%, thứ Bảy 1% ở cả hai nhóm, mỗi ngày 100 000 người. Tính tỉ lệ mua gộp của từng nhóm và giải thích.
3. **(Trung bình)** Viết hàm kiểm tra hai lớp có độc lập không từ bảng 2×2 ở mục 2.
4. **(Quyết định)** Đội giá và đội giao diện cùng muốn sửa trang sản phẩm tuần này. Cần hỏi gì trước khi cho chạy chồng?

Kata đi kèm: `kata_3_assign`. Lời giải: [Phần B](../loi-giai/b.md).

Nguồn: [Tang và cộng sự (2010)](https://research.google/pubs/overlapping-experiment-infrastructure-more-better-faster-experimentation/).
