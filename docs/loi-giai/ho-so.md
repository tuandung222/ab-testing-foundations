# Lời giải hồ sơ và dự án

## Hồ sơ 1

**Vấn đề: SRM.** Với tổng 497 400 người, kỳ vọng mỗi nhóm 248 700, lệch 1600, $z=4.54$, $p\approx6\times10^{-6}$. Nhiều khả năng một số người ở nhóm B rời đi trong lúc chuyển hướng, trước khi được ghi log. Người mạng chậm hoặc ít quan tâm rời đi trước, nên phần còn lại có tỉ lệ đăng ký cao hơn.

**Kiểm tra độ lớn.** Nếu 3200 người bị mất và không ai trong số họ đăng ký, tỉ lệ thật của B là $\frac{0.0515\times247\,100}{250\,300}=5.08\%$. Gần một nửa mức tăng biến mất, $z$ chỉ còn 1.36 ($p\approx0.17$).

**Bước tiếp theo.** Ghi nhận người dùng trước khi chuyển hướng, hoặc cho cả hai nhóm cùng chuyển hướng, rồi chạy lại. Xem bài [C1](../c-phan-tich/01-srm.md).

## Hồ sơ 2

**Vấn đề: dừng khi vừa có ý nghĩa.** Xem mỗi ngày một lần trong 6 ngày, tỉ lệ báo động giả khoảng 15%, không phải 5%. Nhóm mới có 43% số người dự kiến. Với luật O'Brien-Fleming, ở lần xem 6 trên 14 cần $|z|$ khoảng 3.2, còn ở đây $z=2.05$.

**Con số +9% cũng bị thổi phồng**, vì được đọc đúng lúc nó vượt ngưỡng.

**Bước tiếp theo.** Chạy đủ 14 ngày, phân tích một lần. Kết quả ngày 14 vẫn dùng được, miễn là từ giờ không dừng sớm. Xem bài [D1](../d-quy-mo-lon/01-xem-giua-chung.md).

```python
import numpy as np
from abfound.sequential import crossing_probability, obrien_fleming_bounds

print(crossing_probability(np.full(6, 1.96))[-1].round(3))
print(obrien_fleming_bounds(14)[5].round(2))
```

## Hồ sơ 3

**Vấn đề: sai đơn vị phân tích.** Chia theo người nhưng tính sai số theo lượt xem. Theo phương pháp delta, SE của mỗi CTR là $\frac{2.0}{12\sqrt{20\,000}}=0.00118$, SE của hiệu là $0.00167$. Khi đó $z=0.00287/0.00167=1.72$, $p=0.085$.

**Bước tiếp theo.** Chưa đủ bằng chứng. Tính lại bằng phương pháp delta, thêm điều chỉnh theo dữ liệu trước thí nghiệm nếu có. Nếu không có luật nào cho trường hợp này, coi như chưa thắng và cân nhắc chạy bản lớn hơn. Xem bài [C2](../c-phan-tich/02-metric-ti-le.md).

## Hồ sơ 4

**Không có vấn đề đáng kể.** Tỉ lệ chia bình thường ($p=0.49$). Kế hoạch viết trước và được làm theo. Metric chính tăng có ý nghĩa với $p=0.0002$. Metric bảo vệ có cận dưới $-0.37$, nằm trên biên $-0.5$, nên đạt không thua kém. Mẫu số của metric bảo vệ là **mọi người vào thí nghiệm**, không phải người đã đăng ký, nên không có chệch chọn lọc.

**Triển khai được.** Hai điểm nên ghi thêm: lượng người đăng ký tăng nhưng chưa thấy lượng người hoạt động tăng tương ứng, nên giá trị kinh doanh có thể nhỏ hơn con số chính; và nên theo dõi tiếp sau khi triển khai.

Nếu bạn tìm ra lỗi ở hồ sơ này, hãy xem lỗi đó có thay đổi quyết định không. Bác bỏ một thí nghiệm tốt cũng là một quyết định sai.

## Hồ sơ 5

**Vấn đề: "không có ý nghĩa" bị hiểu thành "an toàn".** Khoảng tin cậy của mức tăng tỉ lệ hủy là $-0.19$ đến $+0.89$ điểm phần trăm. Cận trên gấp gần ba lần biên 0.3. Ngay cả ước lượng điểm $+0.35$ cũng đã vượt biên.

**Bước tiếp theo.** Chưa đạt không thua kém. Người hủy email mất luôn doanh thu từ kênh này về sau, nên cần so với phần doanh thu tăng ngắn hạn. Chạy bản lớn hơn, hoặc thử tần suất thấp hơn. Xem bài [B1](../b-thiet-ke/01-metric.md).

## Hồ sơ 6

**Vấn đề: chọn người theo hành vi xảy ra sau khi chia nhóm.** Người chủ động mở khung gợi ý vốn đã muốn mua. So họ với toàn bộ nhóm A là chệch chọn lọc. Dấu hiệu rõ: người ở nhóm B **không** mở khung chỉ mua $\frac{2020-648}{32\,800}=4.2\%$, thấp hơn 5.0% của nhóm A, dù họ không dùng tính năng.

**So đúng** là toàn bộ B với toàn bộ A: $+0.05$ điểm phần trăm, khoảng tin cậy $-0.25$ đến $+0.35$, $p=0.75$. Chưa thấy tác dụng.

**Bước tiếp theo.** Nếu muốn tăng độ nhạy, ghi nhận ở **cả hai** nhóm những người đến đúng vị trí mà khung sẽ hiện, rồi chỉ so họ với nhau. Xem mục 4 bài [B3](../b-thiet-ke/03-chia-nhom.md).

## Hồ sơ 7

**Vấn đề: hai nhóm tranh cùng một lượng khách.** Tổng doanh thu hai tháng đều là 20 tỉ. Nhóm A giảm 0.9 đúng bằng mức nhóm B tăng. Dữ liệu phù hợp với việc công cụ chỉ chuyển doanh thu từ người bán này sang người bán khác.

So với tháng trước không phải bằng chứng chắc chắn, vì mùa vụ có thể che đi thay đổi thật. Nhưng nó đủ để bác bỏ con số "+20% doanh thu sàn".

**Bước tiếp theo.** Đo ở cấp thị trường: chia theo ngành hàng hoặc khu vực ít trùng khách, hoặc chia theo người mua, sao cho mỗi người mua chỉ thấy một phiên bản của cả sàn. Xem bài [E2](../e-gia-dinh-vo/02-cho-hai-chieu.md).

## Hồ sơ 8

**Vấn đề: bộ chấm có lỗi khác nhau ở hai prompt.** Với câu trả lời dài, bộ chấm dễ dãi hơn: nó chấm "tốt" cho 40% câu chưa tốt, so với 20% ở prompt cũ.

**Hiệu chỉnh.** Từ chứng minh Mệnh đề F2.2, tỉ lệ thật là $\frac{\text{quan sát}-(1-c)}{s+c-1}$:

- Prompt cũ: $\frac{0.62-0.20}{0.66}=63.6\%$.
- Prompt mới: $\frac{0.71-0.40}{0.52}=59.6\%$.

Sau hiệu chỉnh, prompt mới không còn tốt hơn. Hai con số này cũng có sai số đáng kể, vì $s$ và $c$ chỉ được ước lượng từ 300 câu, nên không kết luận được prompt mới **kém hơn**.

**Bước tiếp theo.** Chỉ cần nói "chưa có bằng chứng tốt hơn". Sửa bộ chấm để không ưu ái độ dài, hoặc cho người chấm theo cặp, giấu nguồn. Xem bài [F2](../f-hien-dai/02-san-pham-ai.md).

## Dự án tổng hợp

Đoạn code dưới đây cho các con số chính.

```python
import sys

sys.path.insert(0, "scripts")
from du_an import generate

from abfound.stats import cuped, diff_in_means, srm_p_value

d = generate()
b = d["nhom"] == "B"
print("SRM chung:", round(srm_p_value([b.sum(), (~b).sum()], [1, 1]), 3))
for name in ("ios", "android", "android-cu"):
    m = d["thiet_bi"] == name
    counts = [(m & b).sum(), (m & ~b).sum()]
    print(name, counts, f"{srm_p_value(counts, [1, 1]):.1e}")
ok = d["thiet_bi"] != "android-cu"
y = cuped(d["phut_hoc"][ok], d["phut_hoc_truoc"][ok])
r = diff_in_means(y, b[ok])
print("máy không cũ:", round(r.diff, 2), [round(x, 2) for x in r.interval()])
```

**MDE.** $2.8\times20\times\sqrt{2/40\,000} = 0.40$ phút, khoảng 0.86% của 46 phút.

**Điều cần tìm ra.**

1. Kiểm tra SRM trên toàn bộ cho $p=0.16$, trông bình thường. Trên máy Android cũ, nhóm B thiếu khoảng 14% số người, $p\approx10^{-14}$. Nhóm này nhỏ nên bị che khuất trong tổng.
2. Cũng trên máy Android cũ, số phút học **trước** thí nghiệm đã khác nhau: nhóm B thấp hơn 1.1 phút, $p=0.004$. Phiên bản không thể thay đổi quá khứ, nên đây là bằng chứng người học nhiều đã biến mất khỏi nhóm B.
3. Trên iOS và Android đời mới, tỉ lệ chia bình thường. Hiệu ứng sau điều chỉnh là +1.01 phút mỗi người, khoảng tin cậy 0.78 đến 1.24, tương đương khoảng 2%. Không điều chỉnh thì được +1.04, khoảng tin cậy 0.74 đến 1.34. Điều chỉnh làm SE giảm từ 0.153 xuống 0.117.
4. Thời gian tải tăng khoảng 15 ms, cận trên dưới biên 30 ms, đạt không thua kém.

**Quyết định đề xuất.** Không triển khai cho máy Android cũ. Tìm nguyên nhân mất dữ liệu trên loại máy này, nhiều khả năng ứng dụng bị treo. Với hai nhóm máy còn lại, bằng chứng tốt. Tuy nhiên việc tách theo thiết bị được quyết định **sau khi** xem dữ liệu, nên cách thận trọng là sửa lỗi rồi chạy xác nhận trước khi mở toàn bộ. Triển khai ngay cho hai nhóm máy này cũng chấp nhận được nếu nêu rõ lý do và theo dõi tỉ lệ treo.

Dữ liệu được sinh với hiệu ứng thật là +1.0 phút trước khi chặn dưới ở 0, và lỗi treo trên máy Android cũ.
