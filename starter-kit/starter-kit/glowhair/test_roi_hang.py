"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục glowhair: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("KH-111")
    q.enqueue("KH-222")
    q.enqueue("KH-333")

    assert q.roi_hang("KH-333") is True
    q.enqueue("KH-444")  # thêm 1 khách mới theo đề bài

    assert q.to_list() == ["KH-111", "KH-222", "KH-444"]
    assert q.size() == 3
    assert q.tail.value == "KH-444"
    assert q.peek() == "KH-111"


def test_roi_khach_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("KH-111")
    q.enqueue("KH-222")

    assert q.roi_hang("KH-111") is True
    assert q.to_list() == ["KH-222"]
    assert q.size() == 1
    assert q.head.value == "KH-222"
    assert q.tail.value == "KH-222"
