import cv2

img = cv2.imread("mango.png")
h,w,c=img.shape
print('before drawing anything')
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()


# cv2.putText(img, text, org, font, fontScale, color, thickness)---Org means bottom left corner of text

textadded=cv2.putText(img, "text added", (600,700), cv2.FONT_HERSHEY_PLAIN, 5, (255,0,0),25)
cv2.imshow("Image", textadded)
cv2.waitKey(0)
cv2.destroyAllWindows()
