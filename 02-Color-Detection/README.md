# Color Detection using OpenCV

## Introduction
This project detects specific colors in images using Python and OpenCV.
It uses the HSV color space to identify red-colored regions.

## Technologies Used
- Python
- OpenCV
- NumPy
- Matplotlib

## Features
- Load images using OpenCV.
- Convert BGR images into HSV.
- Detect red color using HSV ranges.
- Create binary color masks.
- Combine multiple masks.
- Extract detected color regions.
- Save detection results.

## Project Structure

02-Color-Detection/
│
├── data/
├── outputs/
├── src/
│   └── color_detector.py
├── main.py
├── requirements.txt
└── README.md

## How to Run

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Place an image inside the data folder.
5. Run:

   python main.py

## Output
The program generates:
- red_mask.jpg
- detected_red.jpg

## Learning Outcomes
- Understanding HSV color space.
- Understanding color detection.
- Working with binary masks.
- Extracting objects using masks.
- Creating reusable Python functions.

## Future Improvements
- Detect multiple colors.
- Real-time color detection using a webcam.
- Integrate color detection with a robotic system.