import cv2
import numpy as np

# Create two black canvas images (300x300 pixels) using NumPy
# uint8 represents unsigned 8-bit integers (0-255), standard for image pixels
img1 = np.zeros((300, 300), dtype="uint8")
img2 = np.zeros((300, 300), dtype="uint8")

# Draw a white filled circle on img1
# Parameters: (image, center_coordinates, radius, color_white, thickness_-1_for_fill)
cv2.circle(img1, (150, 150), 100, 255, -1)

# Draw a white filled rectangle on img2
# Parameters: (image, top_left_corner, bottom_right_corner, color_white, thickness_-1_for_fill)
cv2.rectangle(img2, (100, 100), (250, 250), 255, -1)

# BITWISE AND: Results in white only where BOTH the circle and rectangle are white (the intersection)
bitwise_and = cv2.bitwise_and(img1, img2)

# BITWISE OR: Results in white where EITHER the circle OR the rectangle are white (the union)
bitwise_or = cv2.bitwise_or(img1, img2)

# BITWISE NOT: This actually performs an inverse operation on img1
# Note: Your screenshot uses cv2.bitwise_or(img1) here, which is likely a typo in the original code.
# Standard bitwise NOT would be: bitwise_not = cv2.bitwise_not(img1)
# It flips pixels: White (255) becomes Black (0), and Black becomes White.
bitwise_not = cv2.bitwise_not(img1) 

# Display the resulting images in separate windows
cv2.imshow("Circle", img1)
cv2.imshow("Rectangle", img2)
cv2.imshow("AND", bitwise_and)
cv2.imshow("OR", bitwise_or)
cv2.imshow("NOT", bitwise_not)

# Keep the windows open until any key is pressed (0 means indefinite wait)
cv2.waitKey(0)

# Properly close and de-allocate all GUI windows to prevent the program from hanging
cv2.destroyAllWindows()