# GUIDELINE GÁN NHÃN VIDEO ROAD/SVM — PHIÊN BẢN v0
- **Nhóm:** [Tên nhóm] | **Ngày:** 04/12/2026 | **Guideline owner (R1):** [Tên]

## 1. Lớp nhãn chính được chọn (4–5 lớp theo Road v2.0) & Lý do
| Lớp nhãn | Hình vẽ | Thuộc tính bắt buộc | Lý do chọn trên 10 clip của nhóm |
| :--- | :--- | :--- | :--- |
| `lane` | Polyline | `type` (nét liền/đứt), `color` (trắng/vàng), `occluded` | Xuất hiện ở [X]/10 clip, trọng tâm xác định làn |
| `drivable` | Polygon | `occluded` | [X]/10 clip là hẻm không vạch/vạch mờ nên cần vùng chạy được |
| `traffic_light` | BBox | `color` (đỏ/vàng/xanh/tắt/không rõ), `occluded` | Có >= 2 giao lộ có đèn, dễ xảy ra lỗi flicker |
| `traffic_sign` | BBox | `group` (cấm/nguy hiểm/hiệu lệnh/chỉ dẫn), `occluded` | Có >= 2 đoạn nhiều biển báo VN |
| `crosswalk` (hoặc `stop_line`) | Polygon / Polyline | `occluded` | Xuất hiện tại các giao lộ có đèn |

*(Lưu ý: KHÔNG gán xe máy, ô tô, người đi bộ. Nếu xe/người che phần tử đường -> đánh dấu `occluded = true`.)*

## 2. 5 Quy tắc cốt lõi cho chuỗi video (20 frame, 5 fps)
1. **Giữ ID liên tục:** Mỗi vạch/biển/đèn giữ đúng 1 `track_id` từ lúc xuất hiện đến lúc ra khỏi khung hình. Không gộp 2 vật khác nhau vào 1 ID.
2. **Xử lý bị che khuất (`occluded`):** Khi xe máy/ô tô che một phần vạch hoặc biển, vẫn vẽ nối/giữ khung ước lượng và bật `occluded = true`. Nếu bị che kín <= [3] frame rồi hiện lại ở đúng vị trí liên tục -> giữ nguyên ID cũ.
3. **Kết thúc track:** Bật `outside = true` ngay tại frame đầu tiên vật đi hẳn ra khỏi khung hình hoặc bị che kín hoàn toàn không còn nhận diện được.
4. **Mở track mới:** Mở ID mới khi vạch bị đứt đoạn dài qua giao lộ hoặc bị che > [3] frame mà không chắc là cùng một đối tượng (ghi vào `edge_cases.csv`).
5. **Đổi thuộc tính theo thời gian:** Chỉ đổi thuộc tính (VD: `traffic_light.color` đỏ -> xanh) đúng tại frame đèn đổi màu thật; không để thuộc tính nhảy qua lại giữa 2 frame liền nhau (tránh flicker).

## 3. Vùng không gán (Ignore regions)
- Dòng chữ ngày giờ, tốc độ, tọa độ GPS in trên hình camera hành trình.
- Nắp capo xe, cần gạt nước, giá đỡ điện thoại, vết bẩn/phản chiếu trên kính lái.
- Biển báo/đèn quá nhỏ (< [15x15] px) hoặc quá mờ không đọc được nhóm/màu.

## 4. Danh sách ca còn chưa rõ (đưa vào Edge-case log)
1. Vạch sơn bị mờ > 70% hoặc bong tróc loang lổ ở hẻm -> vẽ `lane` hay bỏ qua chỉ vẽ `drivable`?
2. Đèn đếm ngược (số giây) nằm cạnh đèn tín hiệu -> có gộp chung bbox với `traffic_light` không?
3. Biển phụ chữ Việt Nam gắn dưới biển chính -> gán chung 1 bbox hay tách riêng?
