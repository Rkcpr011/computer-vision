import cv2
import matplotlib.pyplot as plt
# Open the image
img = cv2.imread('D:\MyWorkspace\Semester-II\ComputerVision\P7ImageClass_segmentation\Astro.jpg')

# Apply Canny
edges = cv2.Canny(img, 100, 200, 3, L2gradient=True)

#--------------------------------------
plt.figure()
plt.title('Spider')
plt.imsave('dancing-spider-canny.png', edges, cmap='gray', format='png')
plt.imshow(edges, cmap='gray')
plt.show()

#++++++++++++++++++++++++++
cv2.imwrite('bycv2.png', edges)
cv2.imshow('window', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
#++++++++++++++++++++++++++