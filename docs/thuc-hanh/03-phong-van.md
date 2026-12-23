# Hai mươi câu phỏng vấn

Trả lời thành tiếng trong khoảng ba phút trước khi mở phần ý cần có. Tự chấm: đạt khi nêu đủ các ý và cho được một ví dụ của riêng mình.

## Nền tảng

**1. Giải thích p-value cho một người quản lý sản phẩm.**

??? tip "Ý cần có"
    Nếu hai phiên bản không khác nhau thì hiếm khi thấy chênh lệch lớn cỡ này. Không phải xác suất phiên bản B vô dụng. Kèm khoảng tin cậy để nói về độ lớn. (A3)

**2. Vì sao phải ngẫu nhiên hóa, thay vì so người dùng và không dùng tính năng?**

??? tip "Ý cần có"
    Chệch chọn lọc. Ngẫu nhiên hóa cân bằng cả những yếu tố không đo được, về kỳ vọng. Thêm dữ liệu không sửa được chệch. (A1)

**3. Doanh thu lệch rất mạnh. Có dùng được kiểm định t không?**

??? tip "Ý cần có"
    Cần trung bình gần chuẩn, không cần dữ liệu chuẩn. Chia đều giúp độ bất đối xứng của hai nhóm triệt tiêu. Kiểm tra bằng A/A. Cân nhắc chặn trên với ngưỡng định trước. (A2)

**4. Thí nghiệm có p = 0.03. Bạn tin bao nhiêu phần trăm?**

??? tip "Ý cần có"
    Phụ thuộc tỉ lệ ý tưởng thành công và lực kiểm định. Với tỉ lệ 10% và lực 80%, ngưỡng 5% cho khoảng 22% kết quả thắng là giả. Lặp lại nếu quyết định quan trọng. (A4)

## Thiết kế

**5. Thiết kế thí nghiệm cho tính năng phát video tự động.**

??? tip "Ý cần có"
    Giả thuyết, metric chính gắn với giá trị (không chỉ thời lượng xem), metric bảo vệ như tỉ lệ tắt tính năng, dữ liệu di động, đơn vị chia nhóm, cỡ mẫu, thời gian, luật quyết định, hiệu ứng mới lạ. (B1, B2, E3)

**6. Cần bao nhiêu người? Suy ra công thức.**

??? tip "Ý cần có"
    $\delta/\mathrm{SE}=z_{1-\alpha/2}+z_{1-\beta}$, dẫn tới $16\sigma^2/\delta^2$ mỗi nhóm. Hiệu ứng nhỏ đi một nửa cần gấp bốn. (B2)

**7. Không đủ người dùng thì làm gì?**

??? tip "Ý cần có"
    Metric nhạy hơn, giảm phương sai, chỉ phân tích người bị ảnh hưởng, thay đổi lớn hơn, chạy lâu hơn, hoặc không dùng A/B test. (B2, C3)

**8. Có mười metric. Xử lý thế nào?**

??? tip "Ý cần có"
    Phân vai: một metric chính, vài metric bảo vệ, còn lại để chẩn đoán. Luật "tất cả phải đạt" không cần chia $\alpha$ nhưng cần tăng lực. Luật "một trong số" thì phải chia. (B1, D3)

**9. Hai thí nghiệm chạy cùng lúc trên cùng người dùng có sao không?**

??? tip "Ý cần có"
    Không sao nếu chia độc lập và không xung đột. Kết quả là hiệu ứng trung bình trong môi trường hiện tại. Tách khi tổ hợp gây trải nghiệm hỏng. (B3)

## Phân tích

**10. Chia 50:50 nhưng nhận được 50.6:49.4. Bạn làm gì?**

??? tip "Ý cần có"
    Kiểm định $\chi^2$, phụ thuộc số người. Nếu có SRM thì không đọc metric, tìm nguyên nhân theo từng giai đoạn, không bỏ bớt người để cân lại. (C1)

**11. Tính khoảng tin cậy cho CTR khi chia theo người dùng.**

??? tip "Ý cần có"
    Lượt xem của cùng một người có tương quan. Dùng phương pháp delta hoặc bootstrap theo người. Công thức nhị thức cho sai số quá nhỏ. (C2)

**12. CUPED là gì? Khi nào không giúp được?**

??? tip "Ý cần có"
    Trừ phần dự đoán được từ dữ liệu trước thí nghiệm, phương sai còn $1-\rho^2$, không gây chệch. Ít giúp với người mới hoặc metric khó dự đoán. Không dùng biến bị phiên bản ảnh hưởng. (C3)

**13. Tổng thể không có hiệu ứng, nhưng một nhóm con tăng 10%. Triển khai cho nhóm đó không?**

??? tip "Ý cần có"
    Hỏi đã xem bao nhiêu nhóm, nhóm có được nêu trước không, khác biệt giữa các nhóm có ý nghĩa không. Coi là giả thuyết để thử tiếp. (D3)

**14. Doanh thu tăng nhưng tỉ lệ giữ chân giảm nhẹ. Quyết định thế nào?**

??? tip "Ý cần có"
    Dùng luật đã viết trước. So khoảng tin cậy với biên. Quy đổi về giá trị dài hạn, nêu giả định. Đề xuất theo dõi lâu hơn nếu chưa rõ. (B1, E3)

## Tình huống khó

**15. Quản lý muốn dừng sớm vì kết quả đang rất tốt.**

??? tip "Ý cần có"
    Giải thích báo động giả tăng và ước lượng bị thổi phồng. Đưa giải pháp: chạy đủ kế hoạch, hoặc dùng kiểm định tuần tự ngay từ đầu cho lần sau. (D1, D2)

**16. A/B test một tính năng nhắn tin nhóm.**

??? tip "Ý cần có"
    Kết quả của một người phụ thuộc phiên bản của bạn bè. Chia theo cụm, phân tích theo cụm, nêu đánh đổi chệch và phương sai, nêu chiều chệch của thiết kế theo người. (E1)

**17. Ứng dụng gọi xe thử thuật toán điều phối mới.**

??? tip "Ý cần có"
    Hai nhóm tranh cùng nguồn tài xế. Switchback theo khu vực và khung giờ, độ dài khung so với thời gian còn sót, đơn vị phân tích là khung-khu vực. (E2)

**18. Làm sao biết hiệu ứng sẽ còn sau sáu tháng?**

??? tip "Ý cần có"
    Xem hiệu ứng theo số ngày từ lần đầu tiếp xúc, so người mới và người cũ, holdout dài hạn, metric thay thế đã kiểm chứng trên các thí nghiệm cũ. (E3)

**19. Khi nào dùng bandit thay cho A/B test?**

??? tip "Ý cần có"
    Nhiều phương án, vòng đời ngắn, phản hồi nhanh, ưu tiên kết quả trong lúc chạy. Ước lượng sau bandit bị chệch. (F1)

**20. Đánh giá một chatbot mới trước khi mở cho người dùng thế nào?**

??? tip "Ý cần có"
    Bộ câu hỏi thật, so theo cặp, kiểm tra bộ chấm bằng người ở từng phiên bản, chạy ngầm để đo độ trễ và chi phí, mở dần, rồi A/B test. (F2)
