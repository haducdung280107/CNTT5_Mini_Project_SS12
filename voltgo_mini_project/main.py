"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break

        try:
            match chon:
                case "0":
                    print("Tạm biệt!")
                    break
                case "1":
                    bs = input("Biển số: ")
                    pin = input("Phần trăm pin: ")
                    hang, bien_so = tram.xe_den(bs, pin)
                    if hang == "uu_tien":
                        print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
                    else:
                        print(f"Đã xếp {bien_so} vào hàng thường.")
                case "2":
                    bien_so = tram.goi_xe()
                    if bien_so:
                        print(f"Mời xe {bien_so} vào trụ sạc.")
                    else:
                        print("Không có xe nào đang chờ.")
                case "3":
                    bs = input("Biển số: ")
                    if tram.roi_hang(bs):
                        print(f"Đã xoá {chuan_hoa_bien_so(bs)} khỏi hàng chờ.")
                    else:
                        print("Không tìm thấy xe trong hàng chờ.")
                case "4":
                    uu_tien = tram.hang_uu_tien.to_list()
                    thuong = tram.hang_thuong.to_list()
                    print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                    print(f"Thường ({len(thuong)}): {noi(thuong)}")
                    print(f"Gần đây: {noi(list(tram.gan_day))}")
                case "5":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    lich.dat_lich(bs)
                    print(f"Đã đặt lịch cho {bs}.")
                case "6":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    if lich.huy_lich(bs):
                        print(f"Đã huỷ lịch của {bs}.")
                    else:
                        print("Không tìm thấy xe trong lịch sạc.")
                case "7":
                    bs = lich.hoan_tac()
                    if bs:
                        print(f"Đã hoàn tác thao tác của {bs}.")
                    else:
                        print("Không có thao tác nào để hoàn tác.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                case "8":
                    bs = lich.lam_lai()
                    if bs:
                        print(f"Đã làm lại thao tác của {bs}.")
                    else:
                        print("Không có thao tác nào để làm lại.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                case "9":
                    kwh = int(input("Số kWh: ").strip())
                    if kwh < 0:
                        raise ValueError("Số kWh phải là số nguyên >= 0")
                    so_tien = tien_sac(kwh)
                    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(so_tien)}")
                case "10":
                    ket_qua = do_goi_het([1000, 5000, 10000])
                    if ket_qua:
                        for n, ms_list, ms_linked, ms_deque in ket_qua:
                            print(f"n={n}: list={ms_list}ms, LinkedQueue={ms_linked}ms, deque={ms_deque}ms")
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except Exception as e:
            print(f"Lỗi: {e}")

        print()


if __name__ == "__main__":
    main()
