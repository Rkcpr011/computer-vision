import cv2
import torch
# reading a image from any particular location
imageload=cv2.imread('image.png' , cv2.IMREAD_COLOR)
cv2.imshow('opennewwindow',imageload)
cv2.waitKey(0)
cv2.destroyAllWindows()


# grayscale conversion
grsl=cv2.cvtColor(imageload, cv2.COLOR_RGB2GRAY)
cv2.imshow('opennewwindow',grsl)
cv2.waitKey(0)
cv2.destroyAllWindows()


