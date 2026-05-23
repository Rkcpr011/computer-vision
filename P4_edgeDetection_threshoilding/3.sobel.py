import cv2

img=cv2.imread('D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png',cv2.IMREAD_GRAYSCALE)

edges=cv2.Canny(img,50,150)
sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0)
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1)

cv2.imshow('original', img)
cv2.imshow('edges', sobelx)
cv2.imshow('edges', sobely)

cv2.waitKey(0)
cv2.destroyAllWindows()



