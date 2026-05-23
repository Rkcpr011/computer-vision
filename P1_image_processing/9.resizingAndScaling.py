import cv2

img = cv2.imread("mango.png")
h, w, c = img.shape
print(f"before resizing image: Height={h}, Width={w}, Channels={c}")
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()


resized=cv2.resize(img,(224,224))  #not loss of content , just compress
h1, w1, c1 = resized.shape
print(f"after resizing image: Height={h1}, Width={w1}, Channels={c1}")
cv2.imshow("Image", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()