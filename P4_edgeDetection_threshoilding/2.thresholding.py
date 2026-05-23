import cv2

img=cv2.imread('D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png',cv2.IMREAD_GRAYSCALE)

ret,thres_img=cv2.threshold(img,128,255,cv2.THRESH_BINARY)

cv2.imshow('original', img)
cv2.imshow('threffs', thres_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
