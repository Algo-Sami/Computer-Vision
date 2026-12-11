# Image Processing System Using Python and OpenCV

## Introduction
This project demonstrates fundamental image-processing techniques using Python and OpenCV. It allows users to load images, apply different processing operations, and save the results.

## Technologies Used
- Python
- OpenCV
- NumPy
- Matplotlib

## Features
1. Load images.
2. Resize and crop images.
3. Convert images to grayscale.
4. Convert BGR images to HSV.
5. Separate Hue, Saturation, and Value channels.
6. Apply Gaussian blur.
7. Apply binary thresholding.
8. Detect edges using the Canny algorithm.
9. Save processed images.
10. Display visual comparisons.

## Project Structure
```text
01-Image-Processing/
├── data/
├── outputs/
├── src/
│   └── image_processor.py
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

1. Clone or download the repository.
2. Activate your Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Place an image inside the `data` folder.
5. Update the image path in `main.py`.
6. Run:

```bash
python main.py
```

7. Check the `outputs` folder for processed images.

## Learning Outcomes
- Understanding basic image processing.
- Working with image color spaces.
- Understanding image filtering.
- Learning thresholding techniques.
- Understanding edge detection.
- Organizing Python code into reusable functions.

## Future Improvements
- Real-time webcam processing.
- Interactive threshold adjustment.
- Object and color detection.
- Integration with a robotic vision system.