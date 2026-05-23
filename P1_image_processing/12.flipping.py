import cv2

img = cv2.imread("mango.png")
h,w,c=img.shape
print('before drawing anything')
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

flipped=cv2.flip(img,1)
flipped2=cv2.flip(img,-1)
flipped3=cv2.flip(img,0)


cv2.imshow("Image", flipped)
cv2.imshow("Image2", flipped2)
cv2.imshow("Image3", flipped3)
cv2.waitKey(0)
cv2.destroyAllWindows()
