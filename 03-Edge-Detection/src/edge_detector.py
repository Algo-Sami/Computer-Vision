import cv2


def load_image(image_path):
    """Load an image from the given path."""
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError("Image not found!")

    return image


def convert_to_grayscale(image):
    """Convert the original image into grayscale."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray


def apply_gaussian_blur(gray, kernel_size=(5, 5)):
    """Reduce noise before edge detection."""
    blurred = cv2.GaussianBlur(gray, kernel_size, 0)
    return blurred


def detect_edges(blurred, lower_threshold=100, upper_threshold=200):
    """Detect edges using the Canny algorithm."""
    edges = cv2.Canny(blurred, lower_threshold, upper_threshold)
    return edges


def compare_thresholds(blurred):
    """Compare edge detection using different threshold values."""
    edges_low = cv2.Canny(blurred, 50, 100)
    edges_high = cv2.Canny(blurred, 150, 250)

    return edges_low, edges_high


def save_results(gray, blurred, edges, edges_low, edges_high):
    """Save all processed images in the outputs folder."""
    cv2.imwrite("outputs/grayscale.jpg", gray)
    cv2.imwrite("outputs/blurred.jpg", blurred)
    cv2.imwrite("outputs/edges.jpg", edges)
    cv2.imwrite("outputs/edges_low.jpg", edges_low)
    cv2.imwrite("outputs/edges_high.jpg", edges_high)

    print("Edge detection results saved successfully!")