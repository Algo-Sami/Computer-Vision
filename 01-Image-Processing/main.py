import cv2
import matplotlib.pyplot as plt
from src.image_processor import (
    load_image,
    get_dimensions,
    resize_image,
    crop_image,
    convert_to_grayscale,
    convert_to_hsv,
    apply_gaussian_blur,
    apply_threshold,
    detect_edges,
    save_image
)

# Load original image
image = load_image("data/test.jpg")

print("Image Processing System Started!")
print("Original Dimensions:", get_dimensions(image))

# 1. Resize
resized = resize_image(image, 150, 150)
save_image(resized, "outputs/resized.jpg")

# 2. Crop
cropped = crop_image(image, 20, 150, 20, 180)
save_image(cropped, "outputs/cropped.jpg")

# 3. Grayscale
gray = convert_to_grayscale(image)
save_image(gray, "outputs/grayscale.jpg")

# 4. HSV
hsv = convert_to_hsv(image)
save_image(hsv, "outputs/hsv.jpg")

# 5. Gaussian Blur
blurred = apply_gaussian_blur(image)
save_image(blurred, "outputs/blurred.jpg")

# 6. Thresholding
threshold = apply_threshold(image)
save_image(threshold, "outputs/threshold.jpg")

# 7. Edge Detection
edges = detect_edges(image)
save_image(edges, "outputs/edges.jpg")

print("\nAll image processing operations completed!")
print("Check the outputs folder.")

# Display processing results
images = [
    image,
    gray,
    blurred,
    threshold,
    edges
]

titles = [
    "Original",
    "Grayscale",
    "Gaussian Blur",
    "Threshold",
    "Edge Detection"
]

plt.figure(figsize=(15, 8))

for i in range(len(images)):
    plt.subplot(2, 3, i + 1)

    if len(images[i].shape) == 2:
        plt.imshow(images[i], cmap="gray")
    else:
        plt.imshow(cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB))

    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()

plt.savefig(
    "outputs/processing_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()