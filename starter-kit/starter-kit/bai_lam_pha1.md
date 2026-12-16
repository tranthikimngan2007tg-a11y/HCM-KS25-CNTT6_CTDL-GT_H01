# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:Trần Thị Kim Ngân
- **Lớp:HCM-KS25-CNTT6
- **Link repository:https://github.com/tranthikimngan2007tg-a11y/HCM-KS25-CNTT6_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):Windows
- **Phiên bản Python (gõ `python --version`):3.14.6

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_khach |O(n) |for i in range(len(ds_khach)): duyệt tuần tự qua từng phần của danh sách. Trong trường hợp xấu nhất(khách nằm ở cuối danh sách hoặc không tồn tại) hàm phải kiểm tra từ phần tử n, mỗi lần tốn O(1)|

| loc_trung |O(n^2) |Bên trong vòng lặp for if khach["ma_khach"] not in ket_qua: phải duyệt tuần tự qua danh sách ket_qua để kiểm tra xem mã khách có ồn tại chưa. Trong trường hợp xấu nhất(không có khách nào trùng) ket_qua sẽ lớn dần từ 0 đến n -- 1 phần từ tốn O(n cho mỗi lần kiểm tra)|

| goi_het |O(n^2) |Vòng quay while len(ds_cho) > 0: chạy tổng cộng n lần (mỗi lần lấy 1 khách cho tới khi danh sách rỗng). Trong vòn lặp có ds_cho.pop(0) xóa phần tử đầu danh sách, trong python khi xóa phần tử đầu tiên, toàn bộ các phần tử phía sau phải chuyển sang trái 1 ô tốn O(n) cho mỗi lần chuyển|

## 4.2. Hàng khách chờ cắt tóc

> Chấm trực tiếp trên file glowhair/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [ ] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ] size

## 4.3. Lịch hẹn có nút Hoàn tác

> Chấm trực tiếp trên file glowhair/lich_hen.py.

- [ ] huy_hen
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file glowhair/lich_hen.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_hen, huy_hen xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file glowhair/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
