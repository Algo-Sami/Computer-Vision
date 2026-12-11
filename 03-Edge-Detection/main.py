import cv2

from src.edge_detector import (
    load_image,
    convert_to_grayscale,
    apply_gaussian_blur,
    detect_edges,
    compare_thresholds,
    save_results
)

# Load the original image
image = load_image("data/test.jpg")

# Convert image to grayscale
gray = convert_to_grayscale(image)

# Apply Gaussian blur
blurred = apply_gaussian_blur(gray)

# Detect edges using default thresholds
edges = detect_edges(blurred)

# Compare different threshold values
edges_low, edges_high = compare_thresholds(blurred)

# Save all processed images
save_results(gray, blurred, edges, edges_low, edges_high)

# Display results
cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Gaussian Blur", blurred)
cv2.imshow("Canny Edge Detection", edges)
cv2.imshow("Low Threshold (50, 100)", edges_low)
cv2.imshow("High Threshold (150, 250)", edges_high)

cv2.waitKey(0)
cv2.destroyAllWindows()