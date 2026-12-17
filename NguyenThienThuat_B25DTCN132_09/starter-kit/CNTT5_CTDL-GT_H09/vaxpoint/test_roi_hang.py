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


def test_roi_khach_tiem_o_giua_hang():
    q = LinkedQueue()
    for ma in ["VX-111", "VX-222", "VX-333"]:
        q.enqueue(ma)

    assert q.roi_hang("VX-222") is True
    assert q.to_list() == ["VX-111", "VX-333"]
    assert q.size() == 2
    assert q.head.value == "VX-111"
    assert q.tail.value == "VX-333"


def test_roi_khi_hang_rong():
    q = LinkedQueue()
    assert q.roi_hang("VX-111") is False
    assert q.to_list() == []
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None


def test_roi_khi_chi_co_mot_khach():
    q = LinkedQueue()
    q.enqueue("VX-111")
    assert q.roi_hang("VX-111") is True
    assert q.to_list() == []
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None


def test_roi_ma_khong_ton_tai():
    q = LinkedQueue()
    q.enqueue("VX-111")
    q.enqueue("VX-222")
    assert q.roi_hang("VX-999") is False
    assert q.to_list() == ["VX-111", "VX-222"]
    assert q.size() == 2
    assert q.head.value == "VX-111"
    assert q.tail.value == "VX-222"
