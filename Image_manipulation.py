import cv2
import matplotlib.pyplot as plt
import numpy as np

image = cv2.imread(r'Pictures\WIN_20240706_17_03_26_Pro.jpg')


grey_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(grey_img, cmap= 'grey')
plt.title("Greyscale Image")
print("I have changed the image from colours to greyscale. Now, you would see colours of either black, white or gray. Welcome")
plt.show()

crop_img = image[0:750, 400:1000]
color_cropped_img = cv2.cvtColor(crop_img, cv2.COLOR_BGR2RGB)
plt.imshow(color_cropped_img)
plt.title("Cropped Image")
print("I have cropped the image from full size to main view size. Now, you can enjoy looking. Welcome")
plt.show()

h, w = image.shape[:2]
center = (w//2, h//2)
K = cv2.getRotationMatrix2D(center, 56, 1.0)
confirm_rotate = cv2.warpAffine(image, K, (w, h))
Mm = cv2.cvtColor(confirm_rotate, cv2.COLOR_BGR2RGB)
plt.imshow(Mm)
plt.title("Rotated Image")
print("I have rotated the image 56 degrees. But there are black spaces. Welcome")
plt.show()

Bright_matrix = np.ones(image.shape, dtype='uint8')*100
brighter = cv2.add(image, Bright_matrix)
brighten_rbg = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighten_rbg)
plt.title("Brighter Image")
print("I have brightened the image to look more shiny. Now you can sun tan yourself. Welcome")
plt.show()

cv2.imwrite(r"Pictures\Rotated_Image.jpg", confirm_rotate)
cv2.imwrite(r"Pictures\Grey_Image.jpg", grey_img)
cv2.imwrite(r"Pictures\Cropped_Image.jpg", crop_img)
cv2.imwrite(r"Pictures\Brighter_Image.jpg", brighter)