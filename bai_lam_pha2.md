# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Thiện Thuật
- **Lớp:** D25TXCN07-B
- **Link repository:** https://github.com/nthuat256/NguyenThienThuat_B25DTCN132_de09
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file `vaxpoint/hang_doi.py` (phương thức `roi_hang`).

- [x] roi_hang

**Đánh giá:** Phương thức `roi_hang(value)` được cài đặt bằng danh sách liên kết đơn. Hàm duyệt từ `head` để tìm khách có mã cần rời hàng và sử dụng biến `previous` để lưu node đứng trước.

- Nếu tìm thấy ở đầu hàng, hàm cập nhật `head`.
- Nếu tìm thấy ở giữa hàng, hàm nối node trước với node sau node cần xóa.
- Nếu tìm thấy ở cuối hàng, hàm cập nhật `tail` về node đứng trước.
- Nếu xóa phần tử duy nhất, cả `head` và `tail` đều được gán `None`.
- Khi tìm thấy, hàm giảm `_size` và trả về `True`; nếu không tìm thấy, hàm trả về `False` và không thay đổi hàng đợi.

**Kết luận:** Logic xử lý các trường hợp đầu, giữa, cuối và hàng chỉ có một phần tử. Việc thêm khách mới sau khi xóa khách cuối vẫn hoạt động đúng.

## 4.7. Kiểm thử roi_hang với pytest

> Kiểm thử trực tiếp trên file `vaxpoint/test_roi_hang.py`.

### Kết quả chạy `python -m pytest -q test_roi_hang.py`

Kết quả ban đầu với 2 test:

```text
..                                                                       [100%]
2 passed in 0.06s
```

Sau khi bổ sung các trường hợp còn thiếu, chạy bộ test gồm 6 trường hợp:

```text
......                                                                   [100%]
6 passed in 0.06s
```

**Các trường hợp được kiểm thử:**
- `test_roi_khach_tiem_dau_hang`: kiểm tra xóa khách đầu và cập nhật `head`.
- `test_roi_khach_tiem_o_giua_hang`: kiểm tra nối node trước với node sau khi xóa node giữa.
- `test_roi_khach_tiem_cuoi_hang`: kiểm tra cập nhật `tail` và thêm khách mới sau khi xóa.
- `test_roi_khi_hang_rong`: kiểm tra gọi hàm khi hàng rỗng.
- `test_roi_khi_chi_co_mot_khach`: kiểm tra xóa phần tử duy nhất, đưa `head` và `tail` về `None`.
- `test_roi_ma_khong_ton_tai`: kiểm tra hàm trả về `False` và không làm thay đổi hàng.

**Đánh giá:** Cả 6 test đều đạt. Bộ test hiện bao phủ các trường hợp đầu, giữa, cuối và những trường hợp biên chính.

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy `python kiem_chung.py`

Chương trình được chạy trong thư mục `vaxpoint`. Kết quả:

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nhận xét |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Hàm trả về `False`, hàng vẫn rỗng, `head` và `tail` đều là `None`. |
| TH2. Hàng chỉ có 1 khách tiêm | Đúng | Hàm trả về `True`, `head` và `tail` đều trở về `None`, size bằng 0. |
| TH3. Khách cuối rời hàng, sau đó thêm khách mới | Đúng | `tail` được cập nhật về VX-222; thêm VX-444 vẫn nối đúng vào cuối hàng. |
| TH4. Mã tiêm chủng không có trong hàng | Đúng | Hàm trả về `False`, danh sách và size không thay đổi. |

**Nhận xét chung:** Cả 4 trường hợp kiểm chứng đều cho kết quả đúng. Kết hợp với 6 test pytest đạt, phương thức xử lý được các trường hợp biên được yêu cầu.

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do |
|---|---|---|
| Tìm node có giá trị `value` | O(n) | Có thể phải duyệt toàn bộ n node nếu phần tử nằm cuối hàng hoặc không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi liên kết và cập nhật `head`, `tail` hoặc `_size`. |

**Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không?**

**Không.** Hàm vẫn phải tìm node theo giá trị nên thời gian tìm kiếm vẫn là O(n). Danh sách liên kết đôi chỉ giúp xóa node thuận tiện hơn khi đã có tham chiếu đến node đó, nhưng phải tốn thêm bộ nhớ để lưu liên kết `prev`.

**Kết luận cuối cùng:** Phương thức `roi_hang` đáp ứng yêu cầu chức năng. Bộ kiểm thử mở rộng đạt 6/6 và bốn trường hợp trong chương trình kiểm chứng đều cho kết quả đúng. Độ phức tạp thời gian của toàn bộ thao tác là O(n) trong trường hợp xấu nhất.

## Ghi chú rà soát mã nguồn

- `hang_doi.py`: logic `roi_hang` cập nhật `head`, `tail` và `_size` đúng theo các nhánh xử lý.
- `test_roi_hang.py`: có 6 test, bao phủ xóa đầu, giữa, cuối, hàng rỗng, một node và mã không tồn tại.
- `tu_kiem_tra.py`: đã có kiểm tra xóa node ở giữa; đây là chương trình tự kiểm tra bổ sung.
- `kiem_chung.py`: có bốn kịch bản biên tại mục 4.8.
