
import cv2


# reading a image from any particular location
imageload=cv2.imread('image.png' , cv2.IMREAD_COLOR)  #BGR format  reading default nature of opencv


# opencv uses BGR format and Pytorch uses RGB format


# 2. Convert to RGB
img_rgb = cv2.cvtColor(imageload, cv2.COLOR_BGR2RGB)

# another way
b,g,r=cv2.split(imageload) #opencv default channel sequence
R1,G1,B1=cv2.split(img_rgb)  #pytorch requirement
print(b[1],g[1],r[1])
print(R1[1],G1[1],B1[1])

# merging channels
img = cv2.merge([b, g, r])


# access any one channel\\
blue = imageload[:, :, 0]
print(blue[1])
