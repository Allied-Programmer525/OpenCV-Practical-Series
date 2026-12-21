

# 📸 OpenCV Photo Capture Using Keyboard

A simple Python project using **OpenCV** to access a webcam, display a live video feed, and capture photos by pressing the `S` key.

## 🎯 Objective

Learn how to:
- Access a webcam using OpenCV.
- Display a real-time camera feed.
- Capture images using keyboard input.
- Save images in JPG format.
- Release camera resources properly.

## 🛠️ Technologies Used

- Python 3.11
- OpenCV
- VS Code

## 📂 Project Structure

```text
PhotoCapture/
│
├── photo_capture.py
├── requirements.txt
├── README.md
└── captured_photos/
    ├── photo_1.jpg
    ├── photo_2.jpg
    └── photo_3.jpg
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/Allied-Programmer525/opencv-practical-series.git
```

**2. Navigate to the project folder**

```bash
cd opencv-practical-series/HandGesturePhotoCapture
```

**3. Create a virtual environment**

```bash
python3.11 -m venv .venv
```

**4. Activate the environment (macOS/Linux)**

```bash
source .venv/bin/activate
```

**5. Install OpenCV**

```bash
pip install opencv-python
```

## ▶️ Run the Project

```bash
python photo_capture.py
```

## ⌨️ Keyboard Controls

| Key | Function |
|---|---|
| `S` | Capture and save a photo |
| `Q` | Quit the camera |

## 🔍 How It Works

1. OpenCV accesses the webcam using `cv2.VideoCapture(0)`.
2. The live camera feed is displayed using `cv2.imshow()`.
3. The program continuously checks keyboard input using `cv2.waitKey()`.
4. When `S` is pressed, the current camera frame is saved using `cv2.imwrite()`.
5. Each captured photo receives a unique sequential filename.
6. Pressing `Q` releases the camera and closes the window.

## 📷 Output

Captured images are automatically stored inside the `captured_photos/` folder.

Example:

```text
captured_photos/
    photo_1.jpg
    photo_2.jpg
    photo_3.jpg
```

## 🧠 OpenCV Concepts Learned

- `cv2.VideoCapture()`
- `camera.isOpened()`
- `camera.read()`
- `cv2.imshow()`
- `cv2.waitKey()`
- `cv2.imwrite()`
- `camera.release()`
- `cv2.destroyAllWindows()`

## 🚀 Future Improvements

- Add a countdown before capturing.
- Add a capture confirmation message.
- Capture photos using hand gestures.
- Add image filters and effects.

---

**Author:** Neel Shah

**GitHub:** [Allied-Programmer525](https://github.com/Allied-Programmer525)

*Learning OpenCV through practical implementation!* 🚀

