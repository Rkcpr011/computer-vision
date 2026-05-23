"""Problem

ML models need same size grayscale images

Pipeline

Load image

Resize ---> just compressing the size not croping the size

Convert to grayscale

Save"""
import cv2
img = cv2.imread("mango.png")


h, w, c = img.shape
print(f" details of rgb image: Height={h}, Width={w}, Channels={c}")
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# compressing the image in small ---> no content removal , but pixel losses
imgresized = cv2.resize(img, (256, 256))
gray = cv2.cvtColor(imgresized, cv2.COLOR_BGR2GRAY)
cv2.imwrite("processed.jpg", gray)
p,q,r = imgresized.shape
print(f" details of rgb image: Height={p}, Width={q}, Channels={r}")
cv2.imshow("Image", imgresized)
cv2.waitKey(0)
cv2.destroyAllWindows()

# cropping the image into desired size--> content removal , no pixel losses.

