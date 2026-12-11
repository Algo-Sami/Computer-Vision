import cv2

from src.color_detector import (
    load_image,
    convert_to_hsv,
    create_red_mask,
    extract_detected_color,
    save_results
)


# Step 1: Load image
image = load_image("data/test.jpg")

# Step 2: Convert image to HSV
hsv_image = convert_to_hsv(image)

# Step 3: Detect red color
mask = create_red_mask(hsv_image)

# Step 4: Extract detected red objects
result = extract_detected_color(image, mask)

# Step 5: Save results
save_results(mask, result)

# Step 6: Display results
cv2.imshow("Original Image", image)
cv2.imshow("Red Mask", mask)
cv2.imshow("Detected Red Object", result)

cv2.waitKey(0)
cv2.destroyAllWindows()