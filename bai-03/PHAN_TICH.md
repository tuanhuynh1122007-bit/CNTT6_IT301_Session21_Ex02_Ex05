# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến từng giờ | Không cần nhập | `<giờ>h: <số> chuyến` và cuối cùng `Có <n> giờ` | Không có |
| 2. Khung giờ đông nhất | Số giờ `k` (`str`, nguyên từ `1` đến `n`) | `Đông nhất: <khung>, <tổng> chuyến` | `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` |
| 3. Khung giờ vắng nhất | Số giờ `k` (`str`, nguyên từ `1` đến `n`) | `Vắng nhất: <khung>, <tổng> chuyến` | `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` |
| 4. Trung bình trượt | Số giờ `k` (`str`, nguyên từ `1` đến `n`) | `Trung bình trượt <k> giờ (<m> khung): <các giá trị 1 chữ số thập phân>` | `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` |
| 5. Thoát | Chọn `"5"` | `Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `trips = make_trips()`, `hours = len(trips)`.
2. Lặp vô hạn:
   - In menu chính (`1`–`5`), đọc `choice`.
   - `1`: in số chuyến từng giờ và tổng số giờ.
   - `2`, `3`, `4`: đọc `raw_k`, kiểm tra bằng `check_window(raw_k, hours)`; nếu hợp lệ thì gọi `busiest` / `quietest` / `moving_average` và in đúng định dạng; nếu `ValueError` thì in `Lỗi: <thông báo>`.
   - `5`: in `Tạm biệt!` và thoát vòng lặp.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

**Các bước:**
- B1: Nếu `k <= 0` hoặc `k > len(trips)` thì trả `[]`.
- B2: Tính tổng khung đầu tiên `current_sum = sum(trips[:k])`, tạo `sums = [current_sum]`.
- B3: Duyệt `i` từ `k` đến `len(trips) - 1`: cập nhật `current_sum += trips[i] - trips[i - k]`, thêm `current_sum` vào `sums`.
- B4: Trả về `sums`.

```mermaid
flowchart TD
    A["Bắt đầu: trips, k"] --> B{"k <= 0 hoặc k > len(trips)?"}
    B -- Có --> C["Trả []"]
    B -- Không --> D["current_sum = sum(trips[:k]); sums = [current_sum]"]
    D --> E["i = k"]
    E --> F{"i < len(trips)?"}
    F -- Có --> G["current_sum += trips[i] - trips[i - k]"]
    G --> H["sums.append(current_sum); i += 1"]
    H --> F
    F -- Không --> I["Trả sums"]
```

Chạy tay với `k = 3` trên 5 khung đầu (`trips[:7] = [40, 25, 15, 10, 20, 60, 180]`):

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| `0h-2h` | `40 + 25 + 15` (khởi tạo) | — | `80` |
| `1h-3h` | `3h` (`10`) | `0h` (`40`) | `80 + 10 - 40 = 50` |
| `2h-4h` | `4h` (`20`) | `1h` (`25`) | `50 + 20 - 25 = 45` |
| `3h-5h` | `5h` (`60`) | `2h` (`15`) | `45 + 60 - 15 = 90` |
| `4h-6h` | `6h` (`180`) | `3h` (`10`) | `90 + 180 - 10 = 260` |

## 4. Số khung; dấu so sánh trong busiest

- Với `n` giờ và khung dài `k` giờ (`1 <= k <= n`), có **`n - k + 1`** khung liên tiếp.
- Nếu `k > n`, không đủ `k` giờ liên tiếp trong `n` giờ nên số khung bằng `0` (trả `[]` / `None`).
- Trong `busiest`, dùng dấu **`>`** (lớn hơn hẳn) chứ không dùng `>=`: khi gặp khung mới bằng khung lớn nhất hiện tại, điều kiện `sums[start] > best_sum` là `False` nên **giữ nguyên khung sớm hơn**. Ví dụ với `k = 1`, giờ 8 có `510` chuyến (`best_start = 8, best_sum = 510`); đến giờ 18 có `510` chuyến, `510 > 510` là `False` nên vẫn giữ `8h-8h`.

## 5. Số phép cộng và Big-O

Với `n = 300.000`, `k = 100.000` (số khung `m = n - k + 1 = 200.001`):
- **Bản cũ (cộng lại từng khung):** khoảng $m \times (k - 1) \approx 200.001 \times 99.999 \approx 2 \times 10^{10}$ phép cộng. Độ phức tạp thời gian: $O(n \cdot k)$.
- **Bản mới (cửa sổ trượt):** khung đầu cần $k - 1$ phép cộng; $m - 1$ khung sau mỗi khung chỉ 1 phép cộng và 1 phép trừ (2 phép tính). Tổng khoảng $n \approx 300.000$ bước. Độ phức tạp thời gian: $O(n)$, bộ nhớ phụ cho mảng kết quả: $O(n - k + 1)$.
