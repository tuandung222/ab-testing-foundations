# Lời giải phần C

## C1

**Bài 1.** Kỳ vọng 20 000, lệch 400, $z = -400/\sqrt{200\,000\times0.1\times0.9} = -2.98$, $p=0.003$. Chưa vượt ngưỡng $0.0005$ nhưng đáng nghi. Nên xem lệch có tập trung vào một ngày hay một loại thiết bị không.

**Bài 2.** Cần $0.005/\sqrt{0.25/n}>3.48$, tức $n>121\,000$ người.

**Bài 3.** $\frac{0.02}{0.98}\times(\mu-0.5\mu) = +1.02\%\,\mu$. Mất người kém tích cực làm nhóm B trông **tốt hơn** khoảng 1%.

**Bài 4.** "Lệch 0.4% nghe nhỏ, nhưng với số người này thì gần như không thể xảy ra nếu hệ thống chia đúng, tức là một nhóm đang mất người vì lý do nào đó. Nếu những người bị mất là người mua nhiều hoặc mua ít, riêng việc đó đã đủ tạo ra mức tăng 5%. Hãy tìm nguyên nhân trước, rồi chạy lại."

## C2

**Bài 1.** $\sqrt{1+19\times0.3} = \sqrt{6.7} = 2.59$ lần.

**Bài 2.** Khi $N_i=m$, $\mu_N=m$ và $\sigma_N^2=\sigma_{SN}=0$. Phương sai trở thành $\frac{\sigma_S^2}{Km^2} = \frac{\mathrm{Var}(S/m)}{K}$, đúng là phương sai trung bình của $S_i/N_i$.

**Bài 3.** Trước: người 1 nhấp 50 trên 100 lượt, người 2 nhấp 1 trên 1. Tỉ số của tổng $51/101=50\%$, trung bình của tỉ số $75\%$. Sau: người 1 nhấp 60 trên 100, người 2 nhấp 0 trên 1. Tỉ số của tổng $59\%$, trung bình của tỉ số $30\%$.

**Bài 4.** Doanh thu mỗi người dùng được chia vào thí nghiệm, vì nó gộp cả hai: $1.06\times0.95=1.007$, gần như không đổi. Giá trị mỗi đơn tăng có thể chỉ vì các đơn nhỏ biến mất. Nên xem thêm số người mua, vì mất khách mua đơn nhỏ có thể ảnh hưởng lâu dài.

## C3

**Bài 1.** $100\,000\times(1-0.36) = 64\,000$ người.

**Bài 2.** $\mathrm{Var}(Y-X) = 2\sigma^2(1-\rho)$, lớn hơn $\sigma^2$ khi $\rho<\frac12$. So mức thay đổi trước và sau vì vậy có thể làm thí nghiệm **kém nhạy hơn**.

**Bài 3.** Với giá trị gán bằng trung bình, $\mathrm{Var}(X)=0.6\sigma^2$ và $\mathrm{Cov}(X,Y)=0.6\times0.8\,\sigma^2=0.48\sigma^2$. Phần giảm là $\frac{0.48^2}{0.6}=0.384$, tức phương sai giảm 38.4%. Con số này bằng $0.6\times0.8^2$: lợi ích chỉ đến từ người cũ.

**Bài 4.** Thời gian dùng trong tuần thí nghiệm có thể bị phiên bản B thay đổi. Theo Mệnh đề C3.2, điều chỉnh theo nó làm ước lượng chệch đi $-\theta\delta_X$, và tương quan 0.95 chỉ làm sai lầm trông thuyết phục hơn. Đề xuất: dùng thời gian sử dụng của tuần **trước** thí nghiệm.
