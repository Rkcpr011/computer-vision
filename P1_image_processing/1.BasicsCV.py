import cv2
import torch
# reading a image from any particular location
imageload=cv2.imread('image.png' , cv2.IMREAD_COLOR)

if imageload is  not None:
    print('laoding image')
    # this will  open a window

    cv2.imshow('display image' , imageload)
    # this will wait for a key
    cv2.waitKey(0)
    # this will destroy the window
    cv2.destroyAllWindows()
else:
    print('image loaded successfully')

# saving an image
cv2.imwrite('mypython.png',imageload)

