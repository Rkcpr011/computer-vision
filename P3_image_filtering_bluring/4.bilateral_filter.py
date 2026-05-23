
"""Parameters

9 → neighborhood size

75 → color difference threshold

75 → spatial threshold

"""
import cv2



img=cv2.imread("D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png")

blur=cv2.bilateralFilter(img , 9 ,150,150)
cv2.imshow("window", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()