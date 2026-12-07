import cv2


# 1. Load Image
def load_image(image_path):
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Image not found: {image_path}")

    return image


# 2. Get Image Dimensions
def get_dimensions(image):
    return image.shape


# 3. Resize Image
def resize_image(image, width, height):
    return cv2.resize(image, (width, height))


# 4. Crop Image
def crop_image(image, y1, y2, x1, x2):
    return image[y1:y2, x1:x2]


# 5. Convert to Grayscale
def convert_to_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


# 6. Convert to HSV
def convert_to_hsv(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2HSV)


# 7. Apply Gaussian Blur
def apply_gaussian_blur(image, kernel_size=(15, 15)):
    return cv2.GaussianBlur(image, kernel_size, 0)


# 8. Apply Thresholding
def apply_threshold(image, threshold_value=127):
    gray_image = convert_to_grayscale(image)

    _, binary_image = cv2.threshold(
        gray_image,
        threshold_value,
        255,
        cv2.THRESH_BINARY
    )

    return binary_image


# 9. Detect Edges
def detect_edges(image, lower_threshold=100, upper_threshold=200):
    gray_image = convert_to_grayscale(image)

    blurred_image = apply_gaussian_blur(
        gray_image, (5, 5)
    )

    return cv2.Canny(
        blurred_image,
        lower_threshold,
        upper_threshold
    )


# 10. Save Image
def save_image(image, output_path):
    success = cv2.imwrite(output_path, image)

    if not success:
        raise ValueError(f"Could not save image: {output_path}")

    print(f"Saved successfully: {output_path}")