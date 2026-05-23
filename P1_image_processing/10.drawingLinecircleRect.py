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

# cv2.line(img, pt1, pt2, color, thickness)---cv2.line(img, (50, 50), (300, 50), (0, 255, 0), 2)

drwaline=cv2.line(img,(x1,y1),(x2,y2),(0,0,255),5)
cv2.imshow("Image", drwaline)
cv2.waitKey(0)
cv2.destroyAllWindows()


# cv2.rectangle(img, pt1, pt2, color, thickness)---cv2.rectangle(img, (50, 50), (300, 50), (0, 255, 0), 2)

drwaline=cv2.rectangle(img,(x1,y1),(x2,y2),(0,0,255),5)
cv2.imshow("Image", drwaline)
cv2.waitKey(0)
cv2.destroyAllWindows()


#cv2.circle(img, center, radius, color, thickness)---cv2.circle(img, (200, 200), 50, (255, 0, 0), 2)

drwaline=cv2.circle(img,(centrx,centry),50,(0,0,255),5)
cv2.imshow("Image", drwaline)
cv2.waitKey(0)
cv2.destroyAllWindows()
