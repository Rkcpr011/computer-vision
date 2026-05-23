"""Steps

Load image

Print dimensions

Show image
"""
import cv2
img = cv2.imread("image.png")
image2=cv2.imread('gray.jpg')

h, w, c = img.shape
a,b,p=image2.shape
print(f" details of rgb image: Height={h}, Width={w}, Channels={c}")
print(f" details of gray image: Height={a}, Width={b}, Channels={p}")

cv2.imshow("Image", img)
cv2.imshow('show',image2)
cv2.waitKey(0)
cv2.destroyAllWindows()
