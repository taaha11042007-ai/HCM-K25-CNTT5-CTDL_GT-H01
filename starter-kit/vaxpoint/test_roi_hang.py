"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue



def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("KH01")
    q.enqueue("KH02")
    q.enqueue("KH03")

    assert q.roi_hang("KH03") is True

    q.enqueue("KH04")

    assert q.dequeue() == "KH01"
    assert q.dequeue() == "KH02"
    assert q.dequeue() == "KH04"
    assert q.is_empty() is True


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()

    q.enqueue("KH01")
    q.enqueue("KH02")

    ket_qua = q.roi_hang("KH01")

    assert ket_qua is True
    assert q.dequeue() == "KH02"
