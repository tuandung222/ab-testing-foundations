# Tám hồ sơ thí nghiệm

Các hồ sơ là ví dụ giả định, số liệu chỉ để minh họa. Mỗi hồ sơ gồm báo cáo và kết luận của nhóm sản phẩm. Với mỗi hồ sơ, viết ra ba ý trước khi mở [lời giải](../loi-giai/ho-so.md):

1. Kết luận của nhóm có đứng vững không? Vì sao? Có **ít nhất một** hồ sơ không có vấn đề đáng kể.
2. Tính một con số để chứng minh ý của mình.
3. Bước tiếp theo là gì?

## Hồ sơ 1. Trang giới thiệu mới

Chia 50:50 theo cookie. Phiên bản B chuyển hướng người dùng sang một địa chỉ mới.

| | A | B |
|---|---:|---:|
| Số người | 250 300 | 247 100 |
| Tỉ lệ đăng ký | 5.00% | 5.15% |

Khoảng tin cậy của chênh lệch: +0.03 đến +0.27 điểm phần trăm, $p=0.016$.

> **Nhóm kết luận:** tỉ lệ đăng ký tăng 3%, có ý nghĩa thống kê. Hai nhóm lệch nhau 1.3% số người, không đáng kể vì ta so tỉ lệ. Đề nghị triển khai.

## Hồ sơ 2. Nút mua nổi bật hơn

Kế hoạch: 14 ngày, 60 500 người mỗi nhóm. Bảng kết quả được cập nhật mỗi ngày.

| Ngày 6 | A | B |
|---|---:|---:|
| Số người | 25 900 | 25 900 |
| Tỉ lệ mua | 4.00% | 4.36% |

$p=0.041$.

> **Nhóm kết luận:** kết quả đã có ý nghĩa sớm hơn dự kiến, tỉ lệ mua tăng 9%. Dừng thí nghiệm để tiết kiệm thời gian và triển khai.

## Hồ sơ 3. Sắp xếp lại trang tin

Chia theo người dùng, 20 000 người mỗi nhóm.

| | A | B |
|---|---:|---:|
| Lượt xem | 240 000 | 240 600 |
| Lượt nhấp | 24 000 | 24 750 |
| CTR | 10.00% | 10.29% |

Kiểm định hai tỉ lệ trên lượt xem: $z=3.29$, $p=0.001$. Phụ lục của báo cáo ghi thêm: độ lệch chuẩn giữa các người dùng của (lượt nhấp − 0.10 × lượt xem) là 2.0 ở cả hai nhóm.

> **Nhóm kết luận:** bằng chứng rất mạnh với 480 000 quan sát. Triển khai.

## Hồ sơ 4. Rút gọn biểu mẫu đăng ký

Kế hoạch viết trước: 14 ngày, metric chính là tỉ lệ hoàn tất đăng ký, metric bảo vệ là tỉ lệ người vào thí nghiệm còn hoạt động sau 7 ngày với biên không thua kém 0.5 điểm phần trăm. Thí nghiệm chạy đủ 14 ngày, kết quả được phân tích một lần, sau khi mọi người đã đủ 7 ngày theo dõi.

| | A | B | Chênh lệch (khoảng tin cậy 95%) |
|---|---:|---:|---|
| Số người | 60 120 | 59 880 | |
| Hoàn tất đăng ký | 31.0% | 32.0% | +1.0 (+0.47 đến +1.53) |
| Còn hoạt động sau 7 ngày | 22.0% | 22.1% | +0.1 (−0.37 đến +0.57) |

> **Nhóm kết luận:** triển khai. Kỳ vọng tỉ lệ hoàn tất tăng khoảng 1 điểm phần trăm, chưa thấy tác động lên hoạt động sau 7 ngày.

## Hồ sơ 5. Gửi thêm email khuyến mãi

8000 người mỗi nhóm. Biên chấp nhận cho tỉ lệ hủy nhận email là 0.3 điểm phần trăm.

| | A | B | Kết quả |
|---|---:|---:|---|
| Doanh thu mỗi người | 100.0 | 102.1 | $p=0.01$ |
| Tỉ lệ hủy nhận email | 3.00% | 3.35% | $p=0.21$ |

> **Nhóm kết luận:** doanh thu tăng có ý nghĩa, tỉ lệ hủy không thay đổi có ý nghĩa. An toàn để triển khai.

## Hồ sơ 6. Khung gợi ý sản phẩm

40 000 người mỗi nhóm. Khung gợi ý chỉ có ở phiên bản B.

| | Số người | Số người mua | Tỉ lệ |
|---|---:|---:|---:|
| Nhóm A, tất cả | 40 000 | 2 000 | 5.0% |
| Nhóm B, tất cả | 40 000 | 2 020 | 5.05% |
| Nhóm B, đã mở khung gợi ý | 7 200 | 648 | 9.0% |

> **Nhóm kết luận:** phân tích trên người thực sự dùng tính năng cho thấy tỉ lệ mua tăng từ 5% lên 9%, $p<0.001$. Cần triển khai và tìm cách để nhiều người mở khung hơn.

## Hồ sơ 7. Công cụ quảng bá cho người bán

Một sàn thương mại cho nửa số người bán dùng công cụ mới. Doanh thu mỗi nhóm, tính theo tỉ đồng:

| | Tháng trước | Tháng thí nghiệm |
|---|---:|---:|
| Người bán nhóm A | 10.0 | 9.1 |
| Người bán nhóm B | 10.0 | 10.9 |

> **Nhóm kết luận:** người bán dùng công cụ có doanh thu cao hơn 20%. Triển khai cho tất cả sẽ tăng doanh thu sàn khoảng 20%.

## Hồ sơ 8. Prompt mới cho trợ lý học tập

Hai prompt được chạy trên cùng 1000 câu hỏi. Một LLM chấm câu trả lời là "tốt" hoặc "chưa tốt". Prompt mới trả lời dài hơn khoảng 60%.

| | Prompt cũ | Prompt mới |
|---|---:|---:|
| LLM chấm "tốt" | 62% | 71% |

Nhóm cũng cho người chấm lại 300 câu của mỗi prompt để kiểm tra bộ chấm:

| | Prompt cũ | Prompt mới |
|---|---:|---:|
| Câu tốt được LLM chấm "tốt" | 86% | 92% |
| Câu chưa tốt được LLM chấm "chưa tốt" | 80% | 60% |

> **Nhóm kết luận:** prompt mới tốt hơn 9 điểm phần trăm. Bộ chấm có độ chính xác chấp nhận được ở cả hai prompt. Triển khai.
