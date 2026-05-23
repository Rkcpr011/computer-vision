
import cv2
import torch

# reading a image from any particular location
imageload=cv2.imread('image.png' , cv2.IMREAD_COLOR)

# check the type of image size and then change the dimension required in DL.
print(type(imageload))   #it is a numpy array

# image dimension
h,w,c=imageload.shape

print(h,w,c)

#how to  convert imageload into tensor
tensorimageload=torch.from_numpy(imageload)
print(type(tensorimageload))   #it is a tensorimage


# """torch.from_numpy(imageload) does not change the dimension order—it just wraps the same memory as a tensor. That’s why you get HWC, not CHW (or the C×W×H you typed—note that the usual deep-learning format is C×H×W, not C×W×H)."""

# imageload: numpy array of shape (H, W, C) e.g., (2000, 3000, 3)
tensor_hwc = torch.from_numpy(imageload)          # (H, W, C)
tensor_chw = tensor_hwc.permute(2, 0, 1)  # (C, H, W)
print(tensor_chw.shape)  # torch.Size([3, 2000, 3000])
print(tensorimageload.shape)
print(tensorimageload[1,1,1])
print(imageload[1,1,1])