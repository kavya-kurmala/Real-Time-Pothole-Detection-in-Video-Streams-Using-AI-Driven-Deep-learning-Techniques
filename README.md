# Real-Time Pothole Detection in Video Streams Using AI-Driven Deep Learning Technologies

## Project Overview

Road potholes are a major concern for road safety, vehicle maintenance, and transportation infrastructure. Manual pothole identification is time-consuming and requires continuous human monitoring.

This project aims to detect potholes in real time from video streams using Artificial Intelligence and Deep Learning techniques. It uses the YOLOv3-Tiny object detection model with OpenCV to identify potholes in video frames captured through a mobile IP camera.

The application provides a web-based interface developed using Flask, allowing users to access pothole detection functionality through a browser.

## Features

- **Real-Time Detection:** Detects potholes from live video streams.
- **AI-Based Object Detection:** Uses the YOLOv3-Tiny deep learning model.
- **Mobile Camera Integration:** Captures video using a mobile phone's IP camera.
- **Web-Based Application:** Provides an interactive interface using Flask.
- **Image Processing:** Uses OpenCV for video frame processing and object detection.
- **User Authentication:** Includes sign-up and sign-in functionality.
- **Detection Interface:** Provides a dedicated page to start pothole detection.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| OpenCV | Image and video processing |
| YOLOv3-Tiny | Pothole object detection |
| HTML | Web page structure |
| CSS | Styling and user interface |
| JavaScript | Frontend interactions |

## System Architecture

1. **Video Input:** A mobile phone camera provides a live video stream through an IP camera URL.
2. **Frame Extraction:** OpenCV captures individual frames from the video stream.
3. **Preprocessing:** Frames are resized and prepared for model input.
4. **Object Detection:** YOLOv3-Tiny analyzes the frames and identifies potholes.
5. **Detection Output:** Bounding boxes and confidence scores are displayed on detected potholes.
6. **Web Interface:** Flask provides the interface for accessing the detection functionality.

## Project Structure

```text
Real-Time-Pothole-Detection/
│
├── app.py
│
├── templates/
│   ├── signin.html
│   ├── signup.html
│   ├── home.html
│   ├── about.html
│   └── detection.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── model/
│   ├── yolov3-tiny.cfg
│   ├── yolov3-tiny.weights
│   └── coco.names
│
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Real-Time-Pothole-Detection.git
```

### 2. Navigate to the Project Directory

```bash
cd Real-Time-Pothole-Detection
```

### 3. Install Required Dependencies

```bash
pip install flask opencv-python numpy
```

### 4. Download Model Files

Ensure that the YOLOv3-Tiny configuration and weights files are available in the `model/` directory.

### 5. Configure Mobile IP Camera

- Connect your mobile phone and computer to the same Wi-Fi network.
- Start an IP camera application on your mobile phone.
- Obtain the video streaming URL.
- Configure the `MOBILE_CAM_URL` variable in the application.

### 6. Run the Application

```bash
python app.py
```

### 7. Open the Application

Open your browser and navigate to:

```text
http://127.0.0.1:5000/
```

Sign in to the application and navigate to the detection page to start real-time pothole detection.

## Detection Configuration

The project uses the following detection parameters:

| Parameter | Value |
|---|---|
| Detection Model | YOLOv3-Tiny |
| Confidence Threshold | 0.25 |
| Non-Maximum Suppression Threshold | 0.30 |
| Video Source | Mobile IP Camera |
| Processing Library | OpenCV |

## Application Workflow

1. User registers or signs in to the application.
2. User accesses the home page.
3. User navigates to the pothole detection page.
4. The application connects to the mobile IP camera stream.
5. Video frames are processed using OpenCV.
6. YOLOv3-Tiny detects potholes in the frames.
7. Detected potholes are highlighted using bounding boxes.

## Future Enhancements

- Integrate GPS coordinates to identify pothole locations.
- Store detected pothole information in a database.
- Display pothole locations using Google Maps.
- Generate reports containing pothole detection details.
- Improve detection accuracy using a custom-trained pothole detection dataset.
- Deploy the application to a cloud platform.

## Applications

- Smart road monitoring systems.
- Road safety and maintenance.
- Municipal road inspection.
- Intelligent transportation systems.
- Automated infrastructure monitoring.

## Conclusion

This project demonstrates how Artificial Intelligence, Deep Learning, and Computer Vision can be combined to develop a real-time pothole detection system. By integrating YOLOv3-Tiny, OpenCV, and Flask, the application provides an automated approach to identifying potholes from live video streams, supporting safer roads and more efficient road maintenance.

## Author

**Kavya Kurmala**

B.Tech – Computer Science and Engineering

[LinkedIn](https://www.linkedin.com/) | [GitHub](https://github.com/)
