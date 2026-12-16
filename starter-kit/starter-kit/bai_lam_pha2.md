# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 05
- **Họ tên:Trần Thị Kim Ngân
- **Lớp:HCM-KS25-CNTT6
- **Link repository:https://github.com/tranthikimngan2007tg-a11y/HCM-KS25-CNTT6_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://share.gemini.google/FWHxasD56CYM

## 4.6. Khách rời hàng chờ

> Chấm trực tiếp trên file glowhair/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file glowhair/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
============================== warnings summary ===============================
..\..\..\..\..\..\..\..\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\anyio\pytest_plugin.py:14
  C:\Users\Admin\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.

2 passed, 1 warning in 0.03s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("KH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có KH-111, khách đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng KH-111, KH-222, KH-333; khách cuối rời hàng, sau đó thêm KH-444
   roi_hang trả True; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm KH-444: to_list() = ['KH-111', 'KH-222', 'KH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng KH-111, KH-222; gọi roi_hang("KH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['KH-111', 'KH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 khách, khách đó rời hàng | Đúng | |
| TH3. Khách cuối rời hàng, sau đó thêm 1 khách mới | Đúng | |
| TH4. Mã khách không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất (node nằm ở cuối hàng hoặc không tồn tại), hàm phải duyệt tuần tự qua toàn bộ n node từ head.   |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) |Khi đã có con trỏ đến node đứng trước, thao tác gỡ bỏ chỉ cần cập nhật lại các liên kết next (cùng head/tail nếu cần) và giảm _size trong số bước cố định.   |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm bậc trong trường hợp xấu nhất. Việc gỡ node đã biết sẽ nhanh hơn (O(1)) nhờ con trỏ prev, nhưng tìm node có value vẫn phải duyệt danh sách và có độ phức tạp O(n), nên tổng cả hàm vẫn O(n).
