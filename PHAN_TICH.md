# Bài 9 – Bảng xếp hạng Shop nổi bật của Lazada

## 1. Đầu vào và đầu ra

Lớp `ShopRanking` nhận mã kiểu `str` và điểm kiểu `int` hoặc `float`. Hàm `normalize` bỏ khoảng trắng hai đầu rồi chuyển mã thành chữ hoa. Mã hợp lệ gồm SL và đúng ba chữ số từ 0 đến 9. Điểm hợp lệ thuộc đoạn [0, 5]. Các phương thức trả về kết quả để đoạn chạy thử in ra. Mọi thao tác bị từ chối đều giữ nguyên bảng.

| Phương thức | Kết quả bình thường | Trường hợp đặc biệt |
|---|---|---|
| `add(code, rating)` | Chuỗi `Đã thêm SL101: 4.6 sao`. Shop cùng điểm được chèn theo mã tăng dần. | Trả lỗi đầu tiên theo thứ tự `Mã không hợp lệ: SL1A4`, `Điểm không hợp lệ: 5.3`, `Shop đã có: SL101`. Mã viết khác kiểu vẫn tính trùng. |
| `update(code, rating)` | Chuỗi `Đã cập nhật SL105: 3.8 -> 4.95 sao`. Shop có thể lên đầu, xuống cuối hoặc giữ hạng. | Điểm sai trả `Điểm không hợp lệ: 7` ngay cả khi mã không tồn tại. Điểm đúng nhưng không tìm thấy trả `Không có shop SL999`. |
| `top(k)`, k kiểu int | Danh sách chuỗi theo thứ hạng từ 1, ví dụ `["1. SL102 4.9 sao"]`. | k ≤ 0 hoặc bảng rỗng trả []. Nếu k > n thì lấy cả n shop. |
| `rank_of(code)` | Chuỗi `SL103 đứng thứ 2/4` nếu shop ở ô 1 trong bảng 4 shop. | Dùng mã chuẩn hóa khi tra cứu và trả lời. Nếu không tìm thấy, trả `Không có shop SL777`. |

## 2. Cấu trúc dữ liệu và cách chèn

- `board` là danh sách các cặp (mã, điểm) đã xếp. Ô i ứng với hạng i + 1.
- `codes` là tập hợp mã chuẩn hóa. Kiểm tra trùng mất O(1) trung bình. Mỗi mã trong tập xuất hiện đúng một lần trên bảng.
- Cặp a đứng trước b nếu a có điểm cao hơn, hoặc hai điểm bằng nhau và mã a nhỏ hơn theo thứ tự chuỗi.

```text
comes_before(a, b)
    nếu a.điểm khác b.điểm
        trả về a.điểm > b.điểm
    trả về a.mã < b.mã
```

Hàm `_place` thêm một ô ở cuối, giữ cặp mới trong biến riêng rồi dịch sang phải từng shop phải đứng sau cặp mới. Khi dừng, các shop bên trái đều đứng trước cặp mới, các shop đã dịch đều đứng sau. Ghi cặp mới vào ô trống sẽ giữ đúng thứ tự mà không thay đổi thứ tự tương đối của các shop cũ.

## 3. Thuật toán cập nhật điểm

1. **B1.** Nếu điểm ngoài [0, 5], trả lỗi điểm ngay.
2. **B2.** Chuẩn hóa mã và dò vị trí trên bảng.
3. **B3.** Nếu không tìm thấy, trả thông báo thiếu shop.
4. **B4.** Lấy cặp cũ ra bằng `pop(index)` và giữ điểm cũ để tạo thông báo.
5. **B5.** Chèn cặp mới bằng `_place`. Giữ nguyên tập mã.
6. **B6.** Trả thông báo chứa mã, điểm cũ và điểm mới.

```mermaid
flowchart TD
    A([Nhận mã và điểm]) --> B{"Điểm trong [0, 5]?"}
    B -->|Không| C[Trả lỗi điểm]
    B -->|Có| D[Chuẩn hóa mã và tìm vị trí]
    D --> E{Tìm thấy shop?}
    E -->|Không| F[Trả lỗi thiếu shop]
    E -->|Có| G[Lấy shop ra và lưu điểm cũ]
    G --> H[Thêm ô cuối bảng]
    H --> I{Còn shop bên trái cần dịch?}
    I -->|Có| J[Dịch phải và lùi một ô]
    J --> I
    I -->|Không| K[Ghi shop vào ô trống]
    K --> L[Trả thông báo cập nhật]
    C --> M([Kết thúc])
    F --> M
    L --> M
```

Bỏ shop cũ trước giúp phần còn lại vẫn có thứ tự. Nếu chèn thêm mà giữ dòng cũ, cùng một mã sẽ chiếm hai hạng và số shop tăng lên n + 1. Nếu chỉ ghi đè điểm tại vị trí cũ, shop có thể sai hạng. Cách trên đưa số shop từ n xuống n − 1 rồi trở lại n.

## 4. Chạy tay bảy lệnh thêm

Bảng dưới đây ghi từ hạng cao đến thấp. Mỗi dòng bị từ chối giữ nguyên trạng thái của lần thành công gần nhất.

| Lần | Đầu vào (mã, điểm) | Kết quả | Bảng sau lệnh |
|---|---|---|---|
| 1 | `"SL101", 4.6` | Hạng 1 | SL101 (4.6) |
| 2 | `"SL102", 4.9` | Hạng 1 | SL102 (4.9), SL101 (4.6) |
| 3 | `" sl103 ", 4.6` | Hạng 3 vì SL101 < SL103 | SL102 (4.9), SL101 (4.6), SL103 (4.6) |
| 4 | `"SL1A4", 4` | Sai mã | Như lần 3 |
| 5 | `"SL104", 5.3` | Sai điểm | Như lần 3 |
| 6 | `" sl101 ", 4.8` | Trùng SL101 | Như lần 3 |
| 7 | `"SL105", 3.8` | Hạng 4 | SL102 (4.9), SL101 (4.6), SL103 (4.6), SL105 (3.8) |

## 5. Kiểm thử

Mỗi nhóm dùng bảng mới. Hai dòng đổi hạng dùng chung bảng. Các kết quả dài được ghi gọn theo thứ tự mã hoặc hạng.

| Dữ liệu thử | Mong đợi | Thực tế |
|---|---|---|
| Thêm `" sl103 "` điểm 4 rồi SL103 điểm 3 | Từ chối trùng, SL103 hạng 1/1 | Shop đã có: SL103. Hạng 1/1 |
| Thêm SL10, SL1A4, SL1001 viết thường với điểm 7 | Cả ba báo sai mã trước khi xét điểm | Cả ba báo sai mã, mã hiển thị viết hoa |
| Thêm SL109, SL101, SL105 cùng 4.6 | SL101, SL105, SL109 | SL101, SL105, SL109 |
| Có SL101 điểm 5. Thêm và cập nhật với −1 hoặc 5.3, kể cả cập nhật SL999 | Luôn báo lỗi điểm, chỉ còn SL101 điểm 5 | Cả 8 thao tác báo lỗi điểm, SL101 vẫn 5 sao |
| Có SL101 điểm 4 và SL105 điểm 3.8. Đổi SL105 lên 4.95 | SL105, SL101 | SL105, SL101, đủ 2 shop |
| Đổi tiếp SL105 xuống 0 rồi lên 4 | SL105 hạng 2/2 cả hai lần | SL105 hạng 2/2 cả hai lần |
| Có một SL101 điểm 4. Gọi top với −1, 0, 10 | [], [], một dòng SL101 | [], [], `["1. SL101 4 sao"]` |
| Cập nhật `" sl999 "` điểm 4 và tra hạng `" sl777 "` | Báo thiếu SL999 và SL777 | Không có shop SL999, Không có shop SL777 |
| Thêm SL000 đến SL999 điểm 0. Duyệt mã giảm dần hai lượt, lần lượt đổi toàn bộ lên 5 rồi xuống 4 | Mỗi lượt đủ 1.000 mã theo thứ tự SL000 đến SL999, đúng điểm, tổng dưới 3 giây | Đúng cả 1.000 dòng sau mỗi lượt, tổng 0,4203 giây |

Chạy `pytest -q` đạt 6/6 nhóm kiểm thử tự viết. Thời gian đo riêng bằng `perf_counter` gồm 1.000 lần thêm, 2.000 lần cập nhật và hai lần đối chiếu toàn bảng. Kết quả thời gian tùy máy.

## 6. Độ phức tạp

Gọi n là số shop, m = max(0, min(k, n)). Coi mã và điểm có độ dài giới hạn. Bảng và tập mã chiếm tổng cộng O(n) bộ nhớ lưu trữ. Bảng dưới tính bộ nhớ phụ cho mỗi lần gọi theo mô hình thông thường, không tính vùng cấp phát lại của list và set.

| Phương thức | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| add | O(n) xấu nhất | O(1) | Tra tập trung bình O(1), dịch tối đa n cặp. |
| update | O(n) xấu nhất | O(1) | Dò mã, xóa và chèn lại là ba bước tuyến tính nối tiếp. |
| top | O(1 + m) | O(1) ngoài O(m) đầu ra | Chỉ tạo m dòng, không sao chép toàn bảng trước khi duyệt. |
| rank_of | O(n) xấu nhất | O(1) | Dò đến khi gặp mã hoặc hết bảng. Tập mã không lưu vị trí. |

Insertion sort trên dữ liệu bất kỳ có thể mất O(n²). Riêng bài này, sau khi sửa điểm của một shop, chỉ các cặp liên quan đến shop đó có thể sai thứ tự, tối đa n − 1 cặp. Vì vậy chạy lại Insertion sort chuẩn cũng mất O(n) trong tình huống này, nhưng phải duyệt lại cả phần đã đúng. Chèn một lượt tránh các lượt so sánh thừa đó. Ví dụ, nếu shop cuối vẫn đứng cuối và n ≥ 2, bước chèn chỉ so sánh một lần thay vì n − 1 lần. Việc tìm shop vẫn có thể cần n lần kiểm tra mã.
