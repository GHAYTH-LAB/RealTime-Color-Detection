# RealTime Color Detection 

A simple real-time computer vision project that detects a specific color (default: yellow) through your webcam using **Python**, **OpenCV**, and **Pillow**.

## How It Works

1. Captures live video from your webcam
2. Converts each frame from BGR to HSV color space
3. Creates a mask to isolate pixels matching the target color
4. Draws a bounding box around the detected area

## Installation

```bash
git clone https://github.com/GHAYTH-LAB/RealTime-Color-Detection.git
cd RealTime-Color-Detection
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Press **`q`** to quit.
## Changing the Target Color
Edit the BGR value in `main.py`:
```python
yellow_to_detect = (0, 255, 255)  # BGR, not RGB
```
| Color   | BGR             |
|---------|-----------------|
| Red     | `(0, 0, 255)`   |
| Green   | `(0, 255, 0)`   |
| Blue    | `(255, 0, 0)`   |
| Yellow  | `(0, 255, 255)` |
## Requirements
- Python 3.8+
- Webcam