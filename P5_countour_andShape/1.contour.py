import cv2
import numpy as np
img = cv2.imread("D:\MyWorkspace\Semester-II\ComputerVision\P5_countour_andShape\Triangles.png")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, thresh = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY)


contours, hierarchy = cv2.findContours(
    thresh,
    cv2.RETR_TREE,
    cv2.CHAIN_APPROX_SIMPLE
)
# cv2.drawContours(image, contours, contour_index, color, thickness)

cv2.drawContours(img, contours, -1, (255,0,0), 10)

cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()