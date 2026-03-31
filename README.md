# Illegal Parking Detector

A computer vision system that detects vehicles illegally parked in user-defined no-parking zones using **YOLOv8** and **OpenCV**. Built as a BYOP (Bring Your Own Project) submission for the Computer Vision course.

---

## What It Does

- Lets you **draw no-parking zones** directly on a video frame using a simple point-and-click editor
- Runs **YOLOv8 vehicle detection** on every frame of a video (or live webcam)
- Flags any vehicle whose wheels land inside a no-parking zone with a **red bounding box and VIOLATION label**
- Saves an **annotated output video** and a **CSV log** of every violation (timestamp, vehicle class, confidence, coordinates)

### Demo

```
Frame: 142  Violations: 3
[car]      → GREEN box  (clear)
[truck]    → RED box    VIOLATION: truck  ← parked on hatched zone
[car]      → RED box    VIOLATION: car    ← on footpath zone
```

---

## Project Structure

```
illegal_parking_detector/
├── main.py                  # Entry point — run this
├── requirements.txt
├── src/
│   ├── detector.py          # Core detection loop
│   └── zone_editor.py       # Interactive zone drawing tool
├── zones/                   # Saved zone .npy files go here
└── output/                  # Annotated video + CSV log go here
```

---

## Setup

### Prerequisites

- Python 3.10 or higher
- `pip`

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/illegal-parking-detector.git
cd illegal-parking-detector

# 2. (Recommended) Create a virtual environment
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

YOLOv8 weights (`yolov8n.pt`) are downloaded automatically on first run.

---

## Usage

### Step 1 — Define No-Parking Zones

Open the interactive zone editor on your video:

```bash
python main.py zones --video path/to/your_video.mp4
```

**Controls inside the editor:**

| Key / Action | Effect |
|---|---|
| Left click | Add a point to the current polygon |
| Right click | Close and save the current polygon (min. 3 points) |
| `U` | Undo last point |
| `C` | Clear all zones |
| `S` | Save zones and exit |
| `Q` | Quit without saving |

Zones are saved to `zones/zones.npy` by default. You only need to do this once per camera position.

---

### Step 2 — Run Detection

```bash
python main.py detect --video path/to/your_video.mp4
```

Press `Q` in the preview window to stop early.

**Full options:**

```bash
python main.py detect \
  --video   path/to/video.mp4 \   # or '0' for webcam
  --zones   zones/zones.npy \     # zone file from Step 1
  --output  output/result.mp4 \   # annotated video output
  --log     output/violations.csv \ # CSV violation log
  --model   yolov8n.pt \          # model weights (auto-downloaded)
  --conf    0.4 \                  # confidence threshold (0–1)
  --no-show                        # skip live preview (faster)
```

---

## Output

### Annotated Video

Each frame shows:
- **Red polygon overlays** — no-parking zones with "NO PARKING" label
- **Green boxes** — vehicles detected, no violation
- **Red boxes** — vehicles in violation with `VIOLATION: <class>` label
- **HUD** (top-left) — current frame number and running violation count

### Violation Log (`violations.csv`)

```csv
timestamp,frame,vehicle_class,confidence,bbox_x1,bbox_y1,bbox_x2,bbox_y2
2024-11-10 14:32:05,142,car,0.87,310,420,490,610
2024-11-10 14:32:05,142,truck,0.91,512,390,740,640
```

---

## How It Works

```
Input video
    │
    ▼
YOLOv8n detection          ← pretrained on COCO, detects cars/trucks/bikes/buses
    │
    ▼
Bounding box extraction    ← x1, y1, x2, y2 per vehicle
    │
    ├── Bottom-centre point = ((x1+x2)//2, y2)
    │
    ▼
pointPolygonTest()         ← OpenCV: is this point inside any no-parking zone?
    │
    ├── No  → Green bounding box
    └── Yes → Red bounding box + log violation to CSV
```

**Why bottom-centre?** A vehicle's wheels touch the ground at the bottom of its bounding box. Testing the bottom-centre gives a much more accurate reading of whether the vehicle is physically inside a zone than testing the centroid (which is at door height).

---

## Detected Vehicle Classes

| COCO Class ID | Label |
|---|---|
| 2 | car |
| 3 | motorcycle |
| 5 | bus |
| 7 | truck |

---

## Limitations

- Detection accuracy depends on video quality and camera angle. Overhead or angled views work best.
- No temporal filtering — a vehicle momentarily passing through a zone is flagged. A future version could add a time-in-zone threshold.
- Runs at ~10–15 FPS on CPU. For real-time high-resolution processing, a GPU is recommended.

---

## Dependencies

| Package | Version | Purpose |
|---|---|---|
| `ultralytics` | ≥ 8.0.0 | YOLOv8 model and inference |
| `opencv-python` | ≥ 4.8.0 | Frame processing, zone overlay, polygon test |
| `numpy` | ≥ 1.24.0 | Array operations, zone file storage |

---

## License

MIT License — free to use, modify, and distribute.
