# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:** Nguyễn Thiện Thuật
- **Lớp:** D25TXCN07-B
- **Link repository:** https://github.com/nthuat256/NguyenThienThuat_B25DTCN132_de09
- **Hệ điều hành (Windows/macOS):** 
- **Phiên bản Python (gõ `python --version`):** 

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach_tiem | O(n) | Có thể phải duyệt toàn bộ n khách tiêm để tìm mã cần tìm. |
| loc_trung | O(n²) | Mỗi mã phải kiểm tra trong ket_qua bằng phép toán `in`, danh sách này có thể dài gần n phần tử. |
| goi_het | O(n²) | Mỗi lần `pop(0)` phải dịch chuyển các phần tử còn lại trong danh sách. |

## 4.2. Hàng khách tiêm chờ tiêm

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch tiêm có nút Hoàn tác

- [x] huy_tiem
- [x] hoan_tac

## 4.4. Nút Làm lại

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

### b) Mã làm hàm la_doi_xung lỗi

```python
def la_doi_xung(ma):
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Khi chuỗi có độ dài chẵn và các ký tự hai đầu giống nhau, hàm tiếp tục gọi đệ quy với chuỗi rỗng. Điều kiện dừng chỉ kiểm tra độ dài bằng 1 nên chương trình truy cập ma[0] và ma[-1] trên chuỗi rỗng.
