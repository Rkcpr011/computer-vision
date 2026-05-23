# Scaling
# Rotation
# Translation

import cv2
import numpy as np

img=cv2.imread("D:\MyWorkspace\Semester-II\ComputerVision\P1_image_processing\mango.png")

if img is None:
    raise FileNotFoundError(f"Could not read image at: ")

tx = 50   # shift right
ty = 30   # shift down

M = np.float32([[1, 0, tx], [0, 1, ty]])
shifted = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]))

#-------------------------------------
resized = cv2.resize(img, (640, 640)) #one way
resized2=cv2.resize(img , None , fx=1.1 , fy=1.5) #second way
#---------------------------------------
(h, w) = img.shape[:2]
center = (w//2, h//2)
M= cv2.getRotationMatrix2D(center, -45, 1.0)
rotated = cv2.warpAffine(img, M, (w, h))
 #----------------------------------------

flipped_horizontal = cv2.flip(img, 1)
flipped_vertical = cv2.flip(img, 0)
#======================================
cv2.imshow('original',flipped_horizontal)
cv2.imshow('shifted'  ,flipped_vertical)
cv2.waitKey(0)
cv2.destroyAllWindows()