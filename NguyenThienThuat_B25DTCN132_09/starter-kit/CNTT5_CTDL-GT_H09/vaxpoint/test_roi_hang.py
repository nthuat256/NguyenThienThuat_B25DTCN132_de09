"""Kiểm thử phương thức roi_hang của LinkedQueue."""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("VX-111")
    q.enqueue("VX-222")
    q.enqueue("VX-333")

    assert q.roi_hang("VX-333") is True
    assert q.to_list() == ["VX-111", "VX-222"]
    assert q.size() == 2
    assert q.tail.value == "VX-222"

    q.enqueue("VX-444")
    assert q.to_list() == ["VX-111", "VX-222", "VX-444"]


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("VX-111")
    q.enqueue("VX-222")

    assert q.roi_hang("VX-111") is True
    assert q.to_list() == ["VX-222"]
    assert q.head.value == "VX-222"
    assert q.size() == 1
