# Football Analysis Project

## Introduction

This project analyzes football match videos using **Computer Vision** and **Machine Learning** techniques.

The system detects and tracks players, referees, and the football using the **YOLO** object detection model, then analyzes player movements, team possession, and match statistics.

Key techniques used:
- **YOLO** — Real-time object detection for players, referees, and ball
- **K-Means Clustering** — Team classification based on jersey colors
- **Optical Flow** — Camera motion estimation between frames
- **Perspective Transformation** — Convert pixel movements into real-world distances
- **Speed & Distance Calculation** — Per-player metrics across the match

---

## Project Structure

```
football-analysis/
├── main.py
├── yolo_inference.py
├── yolov8x.pt                          # Pretrained YOLO model
├── README
│
├── input_videos/
│   └── sample_match.mp4
│
├── output_videos/
│   ├── analysis_result.avi
│   └── cropped_image.jpg
│
├── models/
│   ├── best.pt
│   └── last.pt
│
├── runs/detect/
│   ├── predict/
│   │   └── 08fd33_4.avi
│   └── predict2/
│       └── 08fd33_4.avi
│
├── stubs/
│   ├── camera_movement_stub.pkl
│   └── track_stubs.pkl
│
├── camera_movement_estimator/
│   ├── __init__.py
│   └── camera_movement_estimator.py
│
├── player_ball_assigner/
│   ├── __init__.py
│   └── player_ball_assigner.py
│
├── speed_and_distance_estimator/
│
├── team_assigner/
│   ├── __init__.py
│   └── team_assigner.py
│
├── trackers/
│   ├── __init__.py
│   └── tracker.py
│
├── view_transformer/
│   ├── __init__.py
│   └── view_transformer.py
│
├── utils/
│   ├── __init__.py
│   ├── bbox_utils.py
│   └── video_utils.py
│
├── training/
│   ├── football-players-detection-1/
│   └── football_training_yolo_v5.ipynb
│
└── development_and_analysis/
    └── color_assignement.ipynb
```

---

## Demo Output

![Football Analysis Demo](demo_output.png)

> Players are tracked with speed (km/h), distance (m), team color classification, ball possession percentage, and camera movement estimation.

---

## Modules

### 1️⃣ YOLO — Object Detection
Detects players, referees, and the football in each frame. YOLO is one of the fastest and most accurate real-time object detection models.

### 2️⃣ K-Means Clustering — Team Classification
Classifies players into teams by analyzing jersey colors:
1. Extract player bounding box
2. Sample pixels from jersey area
3. Apply K-Means clustering
4. Assign player to a team

### 3️⃣ Optical Flow — Camera Motion Estimation
Estimates camera movement between frames, allowing the system to separate player movement from camera movement and track real player displacement.

### 4️⃣ Perspective Transformation
Transforms the image plane into a top-down field view for:
- Real distance estimation
- Accurate player tracking in meters

### 5️⃣ Speed & Distance Calculation
Using tracked positions across frames to calculate:
- Player speed (km/h)
- Total distance covered (meters)

---

## Trained Models

- **YOLOv8x** — Pretrained model (`yolov8x.pt`) included in root directory
- Custom fine-tuned weights stored in `models/` and `runs/`

---

## Requirements

- Python >= 3.8

Install all dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install ultralytics
pip install supervision
pip install opencv-python
pip install numpy
pip install matplotlib
pip install pandas
```

---

## ▶️ How to Run

```bash
python main.py
```

Input video should be placed in `input_videos/`. Output will be saved to `output_videos/`.

---

## 📊 Features

| Feature | Status |
|---|---|
| Player detection | ✅ |
| Ball tracking | ✅ |
| Team classification | ✅ |
| Ball possession estimation | ✅ |
| Player speed calculation | ✅ |
| Distance covered per player | ✅ |

