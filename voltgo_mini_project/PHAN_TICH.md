# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Điền họ tên)
- **Lớp:** (Điền lớp)
- **Link repository:** (Điền link repo)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 186 Stepping 3, Windows 11, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`) | `enqueue`: $O(1)$, `dequeue`: $O(1)$ | Vào cuối ra đầu (FIFO) đều đạt $O(1)$ thực sự, không phải dịch phần tử. | `list` dùng `pop(0)` tốn $O(n)$ do phải dịch toàn bộ phần tử phía sau. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe`: $O(1)$ | Tách rõ 2 mức ưu tiên mà vẫn giữ FIFO trong từng hàng và chống đói tài nguyên bằng `_lien_tiep`. | `heapq` (priority queue) phức tạp hơn và tốn $O(\log n)$ mỗi thao tác. |
| Xe rời hàng chờ (FR-07) | `LinkedQueue` với phương thức `roi_hang` | `roi_hang`: $O(n)$ | Tìm tuyến tính và nối lại con trỏ `next` tại chỗ không cần tạo hàng mới. | Tạo `LinkedQueue` mới rồi lọc qua tốn thêm bộ nhớ $O(n)$. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + 2 `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich`: $O(n)$ (kiểm tra trùng), `hoan_tac`/`lam_lai`: $O(1)$ (đặt) hoặc $O(n)$ (huỷ) | Stack tự nhiên cho LIFO của Undo/Redo; `list` hỗ trợ `insert(vi_tri, ...)` khi hoàn tác huỷ. | Chỉ dùng `list` làm stack vẫn được nhưng `LinkedStack` tách biệt rõ ràng và đạt $O(1)$ cho `push`/`pop`. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: $O(1)$ | Tự động đẩy phần tử cũ nhất khi vượt quá `maxlen=5`, không cần kiểm tra độ dài thủ công. | `list` với `pop(0)` khi dài > 5 tốn $O(k)$ và cần code quản lý thủ công. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `list` các tuple `BANG_GIA` | `tien_sac`: $O(b)$ với $b$ là số bậc giá | Bảng giá có ít bậc ($b=3$), đệ quy thể hiện trực tiếp công thức bậc thang mà không cần vòng lặp. | Vòng lặp `for`/`while` bị cấm theo yêu cầu đề bài. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Chỉ nối node mới vào `self.tail.next` và cập nhật `self.tail`. |
| LinkedQueue.dequeue | $O(1)$ | Chỉ lấy `self.head.value` và dịch `self.head` sang `self.head.next`. |
| LinkedQueue.roi_hang | $O(n)$ | Phải duyệt tuyến tính từ `head` đến khi tìm thấy node có giá trị cần xoá. |
| LichSac.huy_lich | $O(n)$ | `index()` và `pop(vi_tri)` trên `list` đều phải duyệt/dịch tối đa $n$ phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | `ds_lich.insert(vi_tri, bien_so)` phải dịch các phần tử từ `vi_tri` về sau. |
| TramSac.xe_den | $O(n)$ | Phải duyệt qua cả hai hàng chờ để kiểm tra xe đã tồn tại hay chưa. |
| TramSac.goi_xe | $O(1)$ | Chỉ kiểm tra điều kiện `_lien_tiep` và gọi `dequeue()` ở đầu một trong hai hàng. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n=1000: list=0.1ms, LinkedQueue=0.2ms, deque=0.0ms
n=5000: list=6.4ms, LinkedQueue=1.4ms, deque=0.3ms
n=10000: list=18.3ms, LinkedQueue=1.3ms, deque=0.3ms
```

Nhận xét: Khi `n` tăng gấp đôi (từ 5000 lên 10000), thời gian của `list.pop(0)` tăng khoảng 2.9–4 lần (do độ phức tạp tổng khi lấy hết là $O(n^2)$ vì mỗi lần `pop(0)` phải dịch toàn bộ phần tử còn lại). Trong khi đó, `LinkedQueue.dequeue()` và `deque.popleft()` tăng gần như tuyến tính $O(n)$ (chỉ khoảng 1–2 lần) vì mỗi lần lấy ra chỉ tốn $O(1)$. Kết luận: Với VoltGo, nên dùng `LinkedQueue` (hoặc `collections.deque`) cho hàng đợi thay vì `list.pop(0)` để đảm bảo hiệu năng khi lượng xe lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | $O(n)$ | Duyệt qua từng phiên trong `ds_phien` một lần để cộng dồn `kwh`. |
| ai_bo_phien_xong | Sai | $O(n^2)$ | Gọi `ds_phien.remove(phien)` ngay trong vòng `for` vừa làm thay đổi `ds_phien` gốc vừa gây bỏ sót phần tử kế tiếp khi dịch chỉ số. |
| ai_dem_luot | Đúng | $O(n^2)$ | Kết quả đúng nhưng kém hiệu quả do kiểm tra `bs not in [cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` trong mỗi vòng lặp. |
