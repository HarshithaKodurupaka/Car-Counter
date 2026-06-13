# Car Counter using YOLOv8 and SORT

## Overview

This project is a real-time Vehicle Counting System developed using YOLOv8, OpenCV, and SORT Tracking. The system detects, tracks, and counts vehicles crossing a predefined line in a video stream.

## Features

* Real-time vehicle detection using YOLOv8 Nano
* Multi-object tracking using SORT algorithm
* Vehicle counting based on line crossing
* Supports cars, buses, trucks, and motorbikes
* Displays unique object IDs for tracked vehicles
* Accurate counting with reduced duplicate counts

## Technologies Used

* Python
* OpenCV
* YOLOv8 (Ultralytics)
* NumPy
* CVZone
* SORT (Simple Online and Realtime Tracking)

## Project Structure

```text
Car-Counter/
│
├── main.py                 # Main application
├── sort.py                 # SORT tracking algorithm
├── mask.png                # Region of Interest mask
├── cars.mp4                # Vehicle video
├── motorbikes-1.mp4        # Motorbike video
├── people.mp4              # People video
├── yolov8l.pt              # YOLO model weights
├── yolo11n.pt              # YOLO model weights
├── requirements.txt        # Required libraries
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/HarshithaKodurupaka/Car-Counter-.git
```

2. Navigate to the project folder:

```bash
cd Car-Counter-
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

The system will:

* Detect vehicles in the input video.
* Track each vehicle with a unique ID.
* Count vehicles crossing the specified counting line.
* Display the total vehicle count in real time.

## YOLO Model

This project uses **YOLOv8 Nano (YOLOv8n)** for vehicle detection.

## Future Improvements

* Traffic density analysis
* Speed estimation
* Direction-wise vehicle counting
* Live CCTV camera integration
* Dashboard for analytics

