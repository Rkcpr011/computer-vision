import cv2



img=cv2.imread("D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png")


# Replace pixel by the average of its neighbors
blur=cv2.blur(img , (13,13) )
cv2.imshow("window", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()