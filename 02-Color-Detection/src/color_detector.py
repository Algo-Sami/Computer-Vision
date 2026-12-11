import cv2
import numpy as np


def load_image(image_path):
    """Load an image from the given path."""
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Image not found: {image_path}")

    return image


def convert_to_hsv(image):
    """Convert BGR image into HSV color space."""
    return cv2.cvtColor(image, cv2.COLOR_BGR2HSV)


def create_red_mask(hsv_image):
    """Detect red color using two HSV ranges."""

    # First red range
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])

    # Second red range
    lower_red2 = np.array([170, 100, 100])
    upper_red2 = np.array([179, 255, 255])

    # Create masks
    mask1 = cv2.inRange(hsv_image, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv_image, lower_red2, upper_red2)

    # Combine masks
    mask = cv2.bitwise_or(mask1, mask2)

    return mask


def extract_detected_color(image, mask):
    """Extract detected color from the original image."""
    return cv2.bitwise_and(image, image, mask=mask)


def save_results(mask, result):
    """Save detection results."""
    cv2.imwrite("outputs/red_mask.jpg", mask)
    cv2.imwrite("outputs/detected_red.jpg", result)

    print("Detection results saved successfully!")  