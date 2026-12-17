# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Thiện Thuật
- **Lớp:** D25TXCN07-B
- **Link repository:** https://github.com/nthuat256/NguyenThienThuat_B25DTCN132_de09.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
https://chatgpt.com/c/6b236e25-8dc0-83ec-82b1-4027e05e0d3e
## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

**Đánh giá:** Phương thức `roi_hang(value)` đã được cài đặt đúng bằng danh sách liên kết đơn. Hàm duyệt từ `head` để tìm khách có mã cần rời hàng và sử dụng biến `previous` để lưu node đứng trước.

- Nếu tìm thấy ở đầu hàng, hàm cập nhật `head`.
- Nếu tìm thấy ở giữa hàng, hàm nối node trước với node sau node cần xóa.
- Nếu tìm thấy ở cuối hàng, hàm cập nhật `tail` về node đứng trước.
- Nếu xóa phần tử duy nhất, cả `head` và `tail` đều được gán `None`.
- Khi tìm thấy, hàm giảm `_size` và trả về `True`; nếu không tìm thấy, hàm trả về `False` và không thay đổi hàng đợi.

**Kết luận:** Logic xử lý đầy đủ các trường hợp đầu, giữa, cuối và hàng chỉ có một phần tử. Việc thêm khách mới sau khi xóa khách cuối vẫn hoạt động đúng.

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.06s
```

**Đánh giá:** Cả 2 hàm kiểm thử đều đạt:
- `test_roi_khach_tiem_cuoi_hang`: kiểm tra xóa khách cuối, cập nhật `tail`, số lượng phần tử và thêm khách mới sau khi xóa.
- `test_roi_khach_tiem_dau_hang`: kiểm tra xóa khách đầu, cập nhật `head` và số lượng phần tử.

**Nhận xét:** Hai bài test hiện tại kiểm tra trường hợp xóa đầu và cuối. Trường hợp xóa node ở giữa, hàng rỗng, chỉ có một khách và mã không tồn tại được kiểm chứng thêm ở mục 4.8.

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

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

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có. Hàm trả về `False`, hàng vẫn rỗng, `head` và `tail` đều là `None`. |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng | Đúng | Không có. Hàm trả về `True`, `head` và `tail` đều trở về `None`, size bằng 0. |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng | Không có. `tail` được cập nhật về VX-222; thêm VX-444 vẫn nối đúng vào cuối hàng. |
| TH4. Mã tiêm chủng không có trong hàng | Đúng | Không có. Hàm trả về `False`, danh sách và size không thay đổi. |

**Nhận xét chung:** Cả 4 trường hợp kiểm chứng đều cho kết quả đúng. Ngoài ra, hai bài test pytest cũng đạt 2/2. Các kết quả này cho thấy phương thức xử lý đúng các trường hợp biên đã yêu cầu.

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt toàn bộ n node nếu phần tử nằm cuối hàng hoặc không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi một số liên kết và cập nhật head, tail hoặc size nếu cần. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

**Không.** Hàm vẫn phải tìm node theo giá trị nên thời gian tìm kiếm vẫn là O(n). Danh sách liên kết đôi chỉ giúp xóa node thuận tiện hơn khi đã có tham chiếu đến node đó, nhưng phải tốn thêm bộ nhớ để lưu liên kết `prev`.

**Kết luận cuối cùng:** Phương thức `roi_hang` đáp ứng yêu cầu chức năng. Hai bài kiểm thử pytest đều đạt và bốn trường hợp biên trong chương trình kiểm chứng đều cho kết quả đúng. Độ phức tạp của toàn bộ thao tác là O(n) trong trường hợp xấu nhất.
