

# Replace pixel with median, not average
import cv2



img=cv2.imread("D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png")


"""Nearby pixels matter more than far pixels
Smooth but keep structure"""

blur=cv2.medianBlur(img , 5)
cv2.imshow("window", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()