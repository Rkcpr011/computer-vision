import cv2
import numpy as np

img = cv2.imread('D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 0, 200)

result = cv2.bitwise_and(img, img, mask=edges)

cv2.imshow("Masked Image", result)
cv2.waitKey(0)