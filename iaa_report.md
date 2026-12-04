# BÁO CÁO ĐO ĐỒNG THUẬN (IAA) — v0 vs v1
- **2 Overlap clip:** `c01` (giao lộ có đèn) & `c02` (hẻm vạch mờ / xe máy che)
- **Người gán nhãn tham gia:** [Ann1, Ann2, Ann3]
- **Công cụ đo:** `iaa_video.py` (IoU >= 0.5)

## 1. Bảng tổng hợp chỉ số v0 -> v1
| Chỉ số | Ngưỡng đạt | Round 1 (v0) | Round 2 (v1) | Chênh lệch | Nhận xét |
| :--- | :---: | :---: | :---: | :---: | :--- |
| F1 — `lane` | Gần 1.0 | [0.xx] | [0.xx] | [+0.xx] | |
| F1 — `drivable` | Gần 1.0 | [0.xx] | [0.xx] | [+0.xx] | |
| F1 — `traffic_light` | Gần 1.0 | [0.xx] | [0.xx] | [+0.xx] | |
| F1 — `traffic_sign` | Gần 1.0 | [0.xx] | [0.xx] | [+0.xx] | |
| **F1 trung bình (Macro)** | **>= 0.85** | **[0.xx]** | **[0.xx]** | **[+0.xx]** | |
| Độ lệch đường vạch (px) | <= 5 px | [x.x px] | [x.x px] | [-x.x px] | |
| Cohen's kappa (thuộc tính) | >= 0.80 | [0.xx] | [0.xx] | [+0.xx] | |
| ID switch (số lần) | Càng thấp càng tốt | [X] | [X] | [-X] | |
| Flicker (số lần) | 0 | [X] | [X] | [-X] | |

## 2. 3 chỗ đồng thuận thấp nhất ở v0 (xử lý ở Task 5)
1. **[Lớp / Thuộc tính]:** [Chỉ số thấp cụ thể] — Nguyên nhân (Loại A/B/C/D): [...]
2. **[Lớp / Thuộc tính]:** [Chỉ số thấp cụ thể] — Nguyên nhân (Loại A/B/C/D): [...]
3. **[Lớp / Thuộc tính]:** [Chỉ số thấp cụ thể] — Nguyên nhân (Loại A/B/C/D): [...]
