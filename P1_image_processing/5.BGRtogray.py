import cv2

img = cv2.imread("image.png")

if img is None:
    print("Image not found")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow('window',img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("gray.jpg", gray)
