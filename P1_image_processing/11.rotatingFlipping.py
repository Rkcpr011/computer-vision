import cv2

img = cv2.imread("mango.png")
h,w,c=img.shape
print('before drawing anything')
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
offset=228
centrx=w//2
centry=h//2
x1=centrx-offset
y1=centry+offset
x2=centrx+offset
y2=centry-offset
print(x1,y1,x2,y2)

# cv2.getRotationMatrix2D(center, angle, scale)
# cv2.warpAffine(img, M, dsize)
M=cv2.getRotationMatrix2D((centrx,centry),45,1.0)
rotatedimg=cv2.warpAffine(img,M,(w,h))
cv2.imshow("Image", rotatedimg)
cv2.waitKey(0)
cv2.destroyAllWindows()
