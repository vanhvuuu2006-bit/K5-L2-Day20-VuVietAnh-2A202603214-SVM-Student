import csv, os, cv2
import numpy as np

TEAM_NAME = "TeamX"  # Đổi thành tên nhóm của bạn

def parse_time(t):
    parts = [float(x) for x in t.strip().split(":")]
    return parts[0]*3600 + parts[1]*60 + parts[2] if len(parts) == 3 else 0.0

thumbs = []
with open("sources.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        cid = row["clip_id"].strip()
        vpath = os.path.join("raw", row["video_file"].strip())
        if not os.path.exists(vpath):
            print(f"[BO QUA] Chua co file: {vpath}")
            continue

        out_dir = os.path.join("frames", cid)
        os.makedirs(out_dir, exist_ok=True)
        cap = cv2.VideoCapture(vpath)
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        start_sec = parse_time(row["start_time"])
        cap.set(cv2.CAP_PROP_POS_MSEC, start_sec * 1000)

        step = max(1, int(fps / 5.0))  # 5 fps
        i, saved = 0, 0
        while saved < 20:
            ok, frame = cap.read()
            if not ok:
                break
            if i % step == 0:
                saved += 1
                h, w = frame.shape[:2]
                new_h = int(h * 1280 / w)
                resized = cv2.resize(frame, (1280, new_h))
                out_path = os.path.join(out_dir, f"{TEAM_NAME}_{cid}_{saved:03d}.jpg")
                cv2.imwrite(out_path, resized, [int(cv2.IMWRITE_JPEG_QUALITY), 92])
                if saved == 1:
                    t = cv2.resize(resized, (320, 180))
                    cv2.putText(t, f"{cid} ({row['scene']})", (8, 25),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                    thumbs.append(t)
            i += 1
        cap.release()
        print(f"[OK] {cid}: da cat {saved}/20 frame -> {out_dir}")

if thumbs:
    cols = 5
    rows_img = []
    for k in range(0, len(thumbs), cols):
        chunk = thumbs[k:k+cols]
        while len(chunk) < cols:
            chunk.append(np.zeros((180, 320, 3), dtype=np.uint8))
        rows_img.append(np.hstack(chunk))
    cv2.imwrite("contact_sheet.jpg", np.vstack(rows_img))
    print("[OK] Da tao contact_sheet.jpg")
