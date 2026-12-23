# A/B Testing Foundations

Bài giảng tiếng Việt về A/B testing cho Data Scientist. Mỗi bài có ba lớp:

- **Hiểu:** một tình huống sản phẩm và một mô phỏng biết trước đáp án thật.
- **Nền tảng:** công thức thống kê được phát biểu, chứng minh và kiểm chứng bằng test.
- **Tại Big Tech:** cách một công ty lớn xử lý theo tài liệu họ công bố, điều kiện để làm theo, và lời khuyên cho công ty nhỏ.

## Ba câu hỏi cho mọi thí nghiệm

1. Con số này đang ước lượng **đại lượng nào**, có đúng là thứ cần cho quyết định không?
2. **Sai số** của nó là bao nhiêu, và cách tính có khớp với cách chia nhóm không?
3. Con số này được **chọn ra** như thế nào: xem mấy lần, bao nhiêu metric, bao nhiêu nhóm?

## Lộ trình

| Bài | Ý chính | Công ty | Kata |
|---|---|---|---|
| [A1](a-nen-tang/01-ngau-nhien-hoa.md) Vì sao ngẫu nhiên hóa | Chia ngẫu nhiên xóa chệch chọn lọc | Booking.com | |
| [A2](a-nen-tang/02-uoc-luong-sai-so.md) Ước lượng và sai số | Chính xác gấp đôi cần gấp bốn số người | Bing | 1 |
| [A3](a-nen-tang/03-kiem-dinh.md) Kiểm định | Khoảng tin cậy nói nhiều hơn p-value | Microsoft | |
| [A4](a-nen-tang/04-dang-tin-den-dau.md) Kết quả đáng tin đến đâu | 22% kết quả thắng có thể là giả | Nhiều công ty | |
| [B1](b-thiet-ke/01-metric.md) Metric và luật quyết định | Bảo vệ thì tăng lực, không chia $\alpha$ | Spotify | |
| [B2](b-thiet-ke/02-co-mau.md) Cỡ mẫu và MDE | $16\sigma^2/\delta^2$ | Bing | 2 |
| [B3](b-thiet-ke/03-chia-nhom.md) Chia nhóm | Nhiều thí nghiệm chạy chồng được | Google | 3 |
| [C1](c-phan-tich/01-srm.md) SRM | Lệch 1% số người có thể đảo kết luận | Microsoft | 4 |
| [C2](c-phan-tich/02-metric-ti-le.md) Metric tỉ lệ | Sai đơn vị phân tích làm sai số quá nhỏ | Microsoft | 6 |
| [C3](c-phan-tich/03-giam-phuong-sai.md) Giảm phương sai | Phương sai còn $1-\rho^2$ | Bing | 7 |
| [D1](d-quy-mo-lon/01-xem-giua-chung.md) Xem giữa chừng | 14 lần xem cho 22% báo động giả | Optimizely | 5 |
| [D2](d-quy-mo-lon/02-kiem-dinh-tuan-tu.md) Kiểm định tuần tự | Xem lúc nào cũng được, đổi lấy độ rộng | Optimizely, Netflix | 8 |
| [D3](d-quy-mo-lon/03-nhieu-so-sanh.md) Nhiều so sánh | Kết quả thắng bị thổi phồng | Airbnb, Microsoft | |
| [E1](e-gia-dinh-vo/01-mang-xa-hoi.md) Mạng xã hội | Chia theo người bỏ sót lan truyền | LinkedIn, Facebook | |
| [E2](e-gia-dinh-vo/02-cho-hai-chieu.md) Chợ hai chiều | Thắng 20% mà sàn không tăng | DoorDash, LinkedIn | |
| [E3](e-gia-dinh-vo/03-dai-han.md) Dài hạn | Metric thay thế cần nhiều hơn tương quan | Google | |
| [F1](f-hien-dai/01-xep-hang-bandit.md) Xếp hạng và bandit | So trong cùng một người nhạy hơn nhiều | Airbnb | |
| [F2](f-hien-dai/02-san-pham-ai.md) Sản phẩm AI | Bộ chấm có lỗi làm sai kết luận | Microsoft | |

Sau đó là [phần thực hành](thuc-hanh/index.md) với tám hồ sơ, một dự án và hai mươi câu phỏng vấn.

## Kiến thức cần có

Xác suất thống kê cơ bản và Python. Các kết quả dùng lại nhiều lần nằm ở [phụ lục](phu-luc/xac-suat.md).

Repo này chỉ nói về **thí nghiệm ngẫu nhiên**. Suy luận nhân quả từ dữ liệu quan sát (diff-in-diff, propensity score, biến công cụ) là chủ đề khác và không nằm ở đây.

Bắt đầu với [Cách học](cach-hoc.md).
