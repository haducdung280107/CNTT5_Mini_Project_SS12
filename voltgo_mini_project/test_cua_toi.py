from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_01_linked_queue_bien_rong_va_mot_phan_tu():
    """Kiểm tra hàng đợi rỗng báo IndexError và cập nhật head/tail khi thêm/xóa 1 phần tử."""
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0

    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng rỗng"
    except IndexError:
        pass

    q.enqueue("30A-111.11")
    assert q.size() == 1
    assert q.dequeue() == "30A-111.11"
    assert q.is_empty() is True
    assert q.head is None and q.tail is None


def test_02_linked_queue_roi_hang_cac_vi_tri():
    """Kiểm tra roi_hang ở đầu, giữa, cuối, trùng giá trị và không tồn tại."""
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")
    q.enqueue("A")

    # Chỉ xóa node đầu tiên khớp giá trị ("A" ở đầu)
    assert q.roi_hang("A") is True
    assert q.size() == 3
    assert q.head.value == "B"

    # Xóa node ở cuối ("A" ở cuối) -> tail phải lùi về "C"
    assert q.roi_hang("A") is True
    assert q.tail.value == "C"

    # Không tìm thấy -> trả về False
    assert q.roi_hang("X") is False
    assert q.size() == 2


def test_03_linked_stack_rong_va_clear():
    """Kiểm tra pop/peek khi rỗng báo IndexError và clear() đưa stack về rỗng."""
    s = LinkedStack()
    try:
        s.pop()
        assert False, "Phải báo IndexError khi pop ngăn xếp rỗng"
    except IndexError:
        pass

    try:
        s.peek()
        assert False, "Phải báo IndexError khi peek ngăn xếp rỗng"
    except IndexError:
        pass

    s.push(10)
    s.push(20)
    assert s.peek() == 20
    assert s.size() == 2

    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0


def test_04_lich_sac_dat_trung_va_huy_khong_ton_tai():
    """Kiểm tra đặt trùng biển số báo ValueError và hủy biển số không có trả False."""
    ls = LichSac()
    ls.dat_lich("30A-111.11")

    try:
        ls.dat_lich("30A-111.11")
        assert False, "Phải báo ValueError khi đặt trùng biển số"
    except ValueError:
        pass

    assert ls.huy_lich("99Z-999.99") is False
    assert ls.ds_lich == ["30A-111.11"]


def test_05_lich_sac_hoan_tac_va_lam_lai_huy_giua():
    """Kiểm tra hoàn tác trả xe về đúng vị trí cũ và làm lại xóa đúng xe đó."""
    ls = LichSac()
    ls.dat_lich("30A-111.11")
    ls.dat_lich("30A-222.22")
    ls.dat_lich("30A-333.33")

    assert ls.huy_lich("30A-222.22") is True
    assert ls.ds_lich == ["30A-111.11", "30A-333.33"]

    # Hoàn tác hủy -> chèn lại đúng index 1
    assert ls.hoan_tac() == "30A-222.22"
    assert ls.ds_lich == ["30A-111.11", "30A-222.22", "30A-333.33"]

    # Làm lại hủy -> xóa lại index 1
    assert ls.lam_lai() == "30A-222.22"
    assert ls.ds_lich == ["30A-111.11", "30A-333.33"]


def test_06_lich_sac_thao_tac_moi_xoa_lam_lai_va_rong():
    """Kiểm tra thao tác mới xóa sạch _lam_lai và gọi undo/redo khi rỗng trả None."""
    ls = LichSac()
    assert ls.hoan_tac() is None
    assert ls.lam_lai() is None

    ls.dat_lich("30A-111.11")
    ls.hoan_tac()
    ls.dat_lich("30A-999.99")

    # Thao tác đặt mới làm mất lịch sử chờ làm lại
    assert ls.lam_lai() is None
    assert ls.ds_lich == ["30A-999.99"]