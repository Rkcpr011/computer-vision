"""Problem
crop image into desired size , content loss no pixel loss.
"""

"""
here main question is that from where we need to crop? like what should we keep and what should we remove.
for that need to have a centre point first as a basis.
"""

"""
Logic
Find image center
Take 256 pixels around center
"""

import cv2
img = cv2.imread("mango.png")
h, w, c = img.shape
print(f" details of rgb image: Height={h}, Width={w}, Channels={c}")
cv2.imshow("Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# crop the image in small --->  content removal , but no pixel losses
crop_size = 256

# center coordinates
center_y = h // 2
center_x = w // 2

# crop boundaries
y1 = center_y - crop_size // 2
y2 = center_y + crop_size // 2
x1 = center_x - crop_size // 2
x2 = center_x + crop_size // 2
cropped = img[y1:y2, x1:x2]
h,w,c=cropped.shape
print(h,w,c)
print(cropped.shape)  # (256, 256, 3)

cv2.imshow("CenterCropped", cropped)
cv2.waitKey(0)
cv2.destroyAllWindows()

