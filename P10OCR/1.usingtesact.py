# step1. pip install pytesseract opencv-python

import cv2
import pytesseract

# Read image
image = cv2.imread("invoice.jpg")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Optional: apply thresholding
gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

# Run OCR
text = pytesseract.image_to_string(gray)

print("Extracted Text:")
print(text)