# Project 03: Edge Detection System

## Overview
This project detects edges and boundaries in images using OpenCV and the Canny Edge Detection algorithm.

## Features
- Load an image.
- Convert the image into grayscale.
- Apply Gaussian Blur to reduce noise.
- Detect edges using Canny Edge Detection.
- Experiment with different threshold values.
- Save processed images in the outputs folder.

## Technologies Used
- Python
- OpenCV
- NumPy
- Matplotlib

## Project Structure

```text
03-Edge-Detection/
│
├── data/
│   └── test.jpg
│
├── outputs/
│   ├── grayscale.jpg
│   ├── blurred.jpg
│   ├── edges.jpg
│   ├── edges_low.jpg
│   └── edges_high.jpg
│
├── src/
│   └── edge_detector.py
│
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

1. Activate the virtual environment.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the project:

```bash
python main.py
```

## Canny Threshold Experiments

| Thresholds | Result |
|---|---|
| 50, 100 | Detects more edges, including weaker details |
| 100, 200 | Balanced edge detection |
| 150, 250 | Detects mostly stronger edges |

## Learning Outcomes
- Understood grayscale conversion.
- Learned how Gaussian Blur reduces image noise.
- Implemented Canny Edge Detection.
- Understood the effect of threshold values.
- Practiced organizing Python code into reusable functions.