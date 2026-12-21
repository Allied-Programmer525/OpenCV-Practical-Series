# Project 01 - Camera Viewer using OpenCV

## About
This is my first OpenCV practical project. It demonstrates how to access and open a webcam using Python and OpenCV.

## Technologies Used
- Python
- OpenCV

## Features
- Opens the webcam.
- Displays live camera footage.
- Allows the user to close the camera by pressing Q.

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project:

```bash
cd 01_camera_viewer
```

3. Create a virtual environment:

```bash
python3 -m venv venv
```

4. Activate the environment:

```bash
source venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Learning Outcomes
- Understanding OpenCV.
- Opening a webcam using `cv2.VideoCapture()`.
- Reading camera frames using `cap.read()`.
- Displaying frames using `cv2.imshow()`.
- Releasing the camera using `cap.release()`.

## Author
Neel Shah