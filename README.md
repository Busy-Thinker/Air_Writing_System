# Air Writing System

An AI-based Air Writing System that allows users to draw in the air using hand gestures captured through a webcam. The system uses MediaPipe for hand tracking and OpenCV for drawing. It also supports text recognition using Tesseract OCR.



FEATURES

- Real-time hand detection
- Air drawing using index finger
- Gesture-based controls
- Multiple color options
- Save drawings as images
- Convert drawings to text using OCR
- Organized output folder structure


TECHNOLOGIES USED

- Python
- OpenCV
- MediaPipe
- NumPy
- Pytesseract
- Tesseract OCR Engine



PROJECT STRUCTURE

AIR-WRITING-SYSTEM
│
├── output
│   ├── drawings
│   │   └── drawing.png
│   ├── text
│   │   └── recognized_text.txt
│
├── src
│   ├── air_drawing.py
│   ├── gesture_detection.py
│   ├── hand_detection.py
│   ├── test_camera.py
│   ├── text_recognition.py
│
├── requirements.txt
└── README.md



INSTALLATION

1. Create Virtual Environment

python -m venv venv
venv\Scripts\activate

2. Install Dependencies

pip install -r requirements.txt

3. Install Tesseract OCR (Important)

Download from:
https://github.com/UB-Mannheim/tesseract/wiki

After installing, make sure Tesseract is added to system PATH.

Check installation:
tesseract --version



HOW TO RUN

Camera Test:
python src/test_camera.py

Hand Detection:
python src/hand_detection.py

Gesture Detection:
python src/gesture_detection.py

Air Drawing:
python src/air_drawing.py

Text Recognition:
python src/text_recognition.py



CONTROLS (Air Drawing)

Index Finger → Draw  
Index + Middle → Stop  
Thumb + Index → Erase  
Open Palm → Clear  
Press 'c' → Change Color  
Press 's' → Save Drawing  
ESC → Exit  

