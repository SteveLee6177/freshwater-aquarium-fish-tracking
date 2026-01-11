[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/QPBuVTux)

# 🐟 Fish Detection Project

A computer vision system for detecting and tracking fish in video streams using YOLOv8. This project can process both pre-recorded videos and live camera feeds, with support for remote streaming from a Raspberry Pi.

![Fish Detection Demo](https://github.com/username/fish-detection/raw/main/assets/demo.gif)

## 📋 Features

- Real-time fish detection using YOLOv8
- Fish tracking with movement trails
- Data collection and storage in MongoDB
- Remote video streaming from Raspberry Pi

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Camera (for live detection)
- Raspberry Pi with camera module (for remote streaming setup)
- MongoDB (for data collection)

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/dsc333/dsc333-final-project-deliverables-stevenLeecode.git
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the basic detection model
   ```bash
   python fish_model3.py
   ```
   Note: Initial loading may take 1-2 minutes.

## 🧰 Usage

### Basic Fish Detection

```bash
python fish_model3.py
```

Processes a preset video file, detects fish in each frame, and displays the results.

### Fish Tracking with Movement Trails

```bash
python fish_model2.py
```

Tracks individual fish across frames and visualizes their movement patterns with trails.

### Remote Streaming Setup

1. On Raspberry Pi:
   ```bash
   python video2.py
   ```

2. On server/desktop:
   ```bash
   python fish_model.py
   ```

### Run Streamlit App

Warning: The tracked video is not included in this repository since it is over githubs
storage limit so the video will not display.

FastAPI / Database Will not work unless you have my .env file and / or I start the FastAPI.

```bash
streamlit run streamlit_app.py
```



## 🗂️ Project Structure

### Core Files

| File | Description |
|------|-------------|
| `fish_model3.py` | Basic fish detection on preset video |
| `fish_model2.py` | Fish detection with tracking and movement trails |
| `fish_model.py` | Server-side script for processing streamed video and storing data |
| `roboflow_api.py` | Dataset preparation for model training |
| `video.py` | Local video recording utility |
| `video2.py` | Raspberry Pi camera streaming script |

## 📊 Data Collection

The system can store detection results in MongoDB with the following information:
- Timestamp
- Bounding box coordinates
- Detection confidence
- Fish ID (for tracking)
- Movement patterns

## 🔄 Model Training

To improve detection accuracy with your own data:

1. Capture videos of your fish tank
2. Use `roboflow_api.py` to prepare your dataset
3. Follow the YOLOv8 fine-tuning guides in the `/docs` folder

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.


## 🙏 Acknowledgments

- [Ultralytics](https://github.com/ultralytics/ultralytics) for the YOLOv8 model
- [Roboflow](https://roboflow.com/) for dataset management tools