# Lời giải phần A

## A1

**Bài 1.** Hiệu ứng từng người là $2, 0, -1, 3$ nên $\tau=1$. Sáu cách chia cho $0,\ 2.5,\ -0.5,\ 2.5,\ -0.5,\ 2$, trung bình bằng 1. Từng lần chia có thể sai cả dấu, nhưng trung bình thì đúng.

**Bài 2.** Vẫn không chệch nếu tính chẵn lẻ của ngày đăng ký không liên quan tới kết quả tiềm năng. Tình huống làm chệch: một chiến dịch quảng cáo lớn rơi vào ngày lẻ, kéo về nhiều người dùng ít gắn bó. Nhóm A khi đó có cơ cấu khác nhóm B.

**Bài 3.** Con số "gấp 3" gồm hiệu ứng của gói cộng với chệch chọn lọc: người chịu trả tiền vốn đã gắn bó hơn. Thí nghiệm: chọn ngẫu nhiên một nhóm người dùng miễn phí, tặng gói cao cấp trong ba tháng, so tỉ lệ ở lại với nhóm không được tặng. Hiệu ứng này là cho người **được tặng**, và có thể khác hiệu ứng ở người tự mua.

## A2

**Bài 1.** $\sqrt{2\times0.05\times0.95/10\,000} = 0.0031$, tức 0.31 điểm phần trăm.

**Bài 2.** Phương sai của sáu kết quả là $1.833$. Công thức: $S_1^2=\frac23$, $S_0^2=\frac{14}3$, $S_\tau^2=\frac{10}3$, nên $\frac13+\frac73-\frac56 = \frac{11}6 = 1.833$.

**Bài 3.** Phương sai là $S^2\big(\frac1{n_1}+\frac1{N-n_1}\big) = \frac{S^2N}{n_1(N-n_1)}$. Mẫu số lớn nhất khi $n_1=N/2$. Chia 10:90 cho $\frac{1}{0.09N}$ so với $\frac{1}{0.25N}$, gấp 2.78 lần.

**Bài 4.** Báo cáo cả hai con số, và nêu rõ kết quả phụ thuộc một khách hàng. Khoảng tin cậy của metric gốc nhiều khả năng rất rộng. Bước tiếp theo: dùng metric đã chặn trên với ngưỡng định trước, xem tỉ lệ mua hàng có cùng chiều không, và lặp lại thí nghiệm nếu quyết định quan trọng. Không tự ý bỏ khách hàng này rồi chỉ báo cáo con số còn lại.

## A3

**Bài 1.** $z=2.4$, $p=0.016$, khoảng tin cậy $1.2\pm0.98 = [0.22,\ 2.18]$.

**Bài 2.** Hai khoảng là $[8.04,\ 11.96]$ và $[11.04,\ 14.96]$, có chồng nhau. SE mỗi nhóm bằng 1 nên SE của hiệu là $\sqrt2$, $z=3/1.41=2.12$, $p=0.034$. Hiệu có ý nghĩa ở mức 5%.

**Bài 3.** p-value dồn về 1 nghĩa là $|z|$ nhỏ hơn mức phải có, tức sai số chuẩn bị ước lượng **quá lớn**. Nền tảng an toàn nhưng bỏ lỡ nhiều hiệu ứng thật.

**Bài 4.** Dữ liệu nghiêng về phía tốt, tác hại lớn nhất hợp lý chỉ khoảng 0.3%. Với chi phí gần bằng 0, triển khai là lựa chọn chấp nhận được, miễn là nói rõ bằng chứng chưa chắc. Cần hỏi thêm: metric bảo vệ ra sao, thay đổi có dễ hoàn tác không, có làm giao diện phức tạp hơn về lâu dài không, và luật quyết định đã viết trước là gì. Nếu luật yêu cầu phải có ý nghĩa thì làm theo luật.

## A4

**Bài 1.** $\frac{0.8\times0.025}{0.8\times0.025+0.2\times0.5} = \frac{0.02}{0.12} = 16.7\%$.

**Bài 2.** Không có tác dụng thì thắng cả hai lần với xác suất $0.025^2$, có tác dụng thì $0.8^2$: $\frac{0.9\times0.000625}{0.9\times0.000625+0.1\times0.64} = 0.87\%$.

**Bài 3.** Đặt $\frac{0.9\,\alpha/2}{0.9\,\alpha/2+0.08}=0.05$, được $\alpha/2 = \frac{0.05\times0.08}{0.95\times0.9} = 0.0047$, tức $\alpha\approx0.9\%$.

**Bài 4.** Mức tăng 12% từ một thay đổi nhỏ là bất thường, và 3000 người là quá ít để đo doanh thu. Kiểm tra SRM, xem vài đơn hàng lớn nhất nằm ở nhóm nào, kiểm tra việc xem giữa chừng. Sau đó chạy lại với cỡ mẫu tính cho mức tăng hợp lý hơn, chẳng hạn 2 đến 3%. Trong lúc chờ, không báo cáo con số 12%.
