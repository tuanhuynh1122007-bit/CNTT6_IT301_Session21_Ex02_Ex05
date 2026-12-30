# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mã đã nhập | Không cần nhập | `<stt>. <mã>` và cuối cùng `Có <n> mã` | Không có |
| 2. Kiểm tra lô | Chuỗi mã cách nhau bởi `,` (`str`) | `Lô <n> mã: không có mã lặp` hoặc `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)` | `Lỗi: Lô không có mã nào` / `Lỗi: Mã đơn không hợp lệ: <chuỗi>` |
| 3. Nhập lô | Chuỗi mã cách nhau bởi `,` (`str`) | `Đã nhập <a> mã, bỏ <b> mã trùng` (+ `Mã bị bỏ: ...` nếu có) | `Lỗi: Lô không có mã nào` / `Lỗi: Mã đơn không hợp lệ: <chuỗi>` (không nhập mã nào) |
| 4. Tra một mã | Mã đơn (`str`) | `Mã <mã> ở vị trí <i>` hoặc `Chưa có mã <mã>` | `Lỗi: Mã đơn không hợp lệ: <chuỗi>` |
| 5. Thoát | Chọn `"5"` | `Hệ thống có <n> mã. Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `stock = make_stock()`, `known = set(stock)`, `positions = {code: i for i, code in enumerate(stock, 1)}`.
2. Lặp menu chính (`1`–`5`):
   - `1`: duyệt `stock` in theo thứ tự nhập (từ 1).
   - `2`: gọi `parse_batch` chuẩn hóa toàn bộ lô → gọi `first_duplicate(codes)`.
   - `3`: gọi `parse_batch` (nếu có mã sai thì dừng ngay, không đổi dữ liệu) → gọi `import_batch(stock, known, codes)` → cập nhật `positions` cho các mã mới thêm.
   - `4`: gọi `position_of(positions, raw_code)` để tra trực tiếp bằng từ điển ($O(1)$).
   - `5`: in `Hệ thống có <n> mã. Tạm biệt!` và thoát.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

**Các bước:**
- B1: Tạo từ điển rỗng `seen = {}` (lưu `mã -> vị trí lần đầu`).
- B2: Duyệt `codes` từ trái sang với `index` bắt đầu từ `1`.
- B3: Nếu `code in seen` → trả ngay `(seen[code], index)` (lần lặp gặp đầu tiên).
- B4: Ngược lại, ghi `seen[code] = index`.
- B5: Hết vòng lặp không thấy trùng → trả `None`.

```mermaid
flowchart TD
    A["Bắt đầu: codes"] --> B["seen = {}; index = 1"]
    B --> C{"Còn phần tử?"}
    C -- Có --> D{"code in seen?"}
    D -- Có --> E["Trả (seen[code], index)"]
    D -- Không --> F["seen[code] = index; index += 1"]
    F --> C
    C -- Không --> G["Trả None"]
```

Chạy tay với lô `["AH000201", "AH000202", "AH000203", "AH000202", "AH000201"]`:

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | `AH000201` | Chưa | `{AH000201: 1}` |
| 2 | `AH000202` | Chưa | `{AH000201: 1, AH000202: 2}` |
| 3 | `AH000203` | Chưa | `{AH000201: 1, AH000202: 2, AH000203: 3}` |
| 4 | `AH000202` | **Rồi** (vị trí `2`) | Trả ngay `(2, 4)` |

## 4. Ba cấu trúc dữ liệu song song

- **`stock` (`list`)**: giữ đúng **thứ tự nhập** để chức năng 1 in ra `<stt>. <mã>`. Cập nhật khi thêm mã mới ở chức năng 3.
- **`known` (`set`)**: trả lời nhanh câu hỏi *"mã đã tồn tại trong hệ thống hay chưa?"* ($O(1)$ trung bình) khi nhập lô ở chức năng 3. Cập nhật song song với `stock`.
- **`positions` (`dict`)**: trả lời nhanh câu hỏi *"mã đang nằm ở vị trí thứ mấy (từ 1)?"* ($O(1)$ trung bình) ở chức năng 4. Cập nhật ngay sau khi nhập thêm mã mới ở chức năng 3.

## 5. Số phép so và Big-O

Với lô `n = 200.000` mã không lặp:
- **Bản cũ:** so từng mã với mọi mã đứng trước, tổng số phép so là $\frac{n(n-1)}{2} \approx 2 \times 10^{10}$ phép so.
- **So sánh Big-O:**

| Thao tác | Cách cũ (list) | Cách mới (set / dict) |
|---|---|---|
| Kiểm tra lô (`first_duplicate`) | $O(m^2)$ | $O(m)$ |
| Nhập lô (`import_batch`) | $O(m \cdot (n + m))$ | $O(m)$ trung bình |
| Tra một mã (`position_of`) | $O(n)$ | $O(1)$ trung bình |
