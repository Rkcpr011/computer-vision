import cv2

img = cv2.imread("D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Create mask
ret, mask = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

# Apply mask
masked = cv2.bitwise_and(img, img, mask=mask)

cv2.imshow('orginal',img)

cv2.imshow("Mask", mask)
cv2.imshow("Masked Image", masked)
cv2.imshow('grayscale',gray)
cv2.waitKey(0)
cv2.destroyAllWindows()