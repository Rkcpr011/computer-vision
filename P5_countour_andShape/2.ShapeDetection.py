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
#=+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++



# now shape detection begins
# cv2.approxPolyDP(curve, epsilon, closed)
# 1. curve---The original contour (list of points)
# epsilon---Maximum distance between original contour and approximated contour
# True---closed boundary
# what drawContours returns::A new contour with fewer points

# Step 3: Loop through contours
for cnt in contours:
    # Perimeter of contour
    perimeter = cv2.arcLength(cnt, True)

    # Approximation
    epsilon = 0.03 * perimeter
    approx = cv2.approxPolyDP(cnt, epsilon, True)

    # Number of vertices
    vertices = len(approx)

    if vertices == 3:
        shape = "Triangle"
    elif vertices == 4:
        shape = "Rectangle"
    elif vertices > 4:
        shape = "Circle"
    else:
        shape = "Unknown"

    # Label shape
    x, y = approx[0][0]
    cv2.putText(img, shape, (x, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (0,0,255), 2)

cv2.imshow("Shape Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
