# BÁO CÁO ĐÁNH GIÁ PRE-LABEL (TASK 2)
- **Clip thử nghiệm:** `c03` (20 frame — giao lộ có đèn / vạch rõ)
- **Model sử dụng:**
  - Vạch làn / vùng chạy được: [VD: YOLOP / SegFormer / Dự phòng của lớp]
  - Đèn / biển báo: [VD: YOLO COCO / Dự phòng của lớp]

## 1. Thống kê trên 10 track đầu tiên
| Loại đánh giá | Số track | Tỉ lệ (%) | Ghi chú lỗi điển hình |
| :--- | :---: | :---: | :--- |
| Giữ (Accept — đúng hoàn toàn) | [0] | [0%] | |
| Sửa (Edit — chỉnh hình/thuộc tính) | [0] | [0%] | [VD: lệch vạch > 5px, thiếu màu đèn] |
| Xoá (Delete — nhận diện sai) | [0] | [0%] | [VD: nhận nhầm đèn hậu xe máy là đèn giao thông] |
| Bỏ sót (Missed — phải vẽ thêm) | [0] | — | [VD: không có biển báo VN, mất vạch mờ] |
| **Tổng track pre-label (Giữ+Sửa+Xoá)** | **[10]** | **100%** | |

- **Số ID switch trước khi sửa:** [X] lần.

## 2. 3 chỗ model bỏ sót / sai nghiêm trọng trên cảnh Việt Nam (đưa vào `edge_cases.csv`)
1. **[Clip/Frame]:** [VD: Không nhận diện được biển báo tròn nền xanh/đỏ theo QCVN 41 và biển phụ.]
2. **[Clip/Frame]:** [VD: Khi dòng xe máy cắt ngang, vạch làn bị đứt và model tạo ID mới liên tục.]
3. **[Clip/Frame]:** [VD: Model COCO nhận được khung `traffic_light` nhưng không phân loại được màu đỏ/vàng/xanh và hay nhầm đồng hồ đếm ngược.]

## 3. Chốt phương án Pre-label cho Round 1
- **Quyết định:** [Dùng pre-label cho lớp ... / Vẽ tay bằng keyframe + nội suy cho lớp ...]
- **Lý do (2 dòng):** [Dòng 1: Tiết kiệm thời gian khung ban đầu cho lớp ... / Dòng 2: Lớp ... tỉ lệ xoá quá cao nên vẽ keyframe nhanh và sạch hơn.]
