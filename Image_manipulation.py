import cv2, time as t
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread(r'C:\Users\aniru\OneDrive\Documents\Sourish\Documents\Amazon_Factory.jpg')
cv2.imshow("Welcome", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Next Customer")
t.sleep(1)
print("Hello, Mam. I wanted to start the process in front of you. LETS BEGIN!")

image = cv2.imread(r'Pictures\WIN_20240706_17_03_26_Pro.jpg')

#Changing Colours to Gray image using plt.show()
grey_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(grey_img, cmap= 'grey')
plt.title("Greyscale Image")
print("I have changed the image from colours to greyscale. Now, you would see colours of either black, white or gray. Welcome")
plt.show()

#Cropping the image to a specific area showing the main pixels on the screen
crop_img = image[0:700, 350:1000]
color_cropped_img = cv2.cvtColor(crop_img, cv2.COLOR_BGR2RGB)
plt.imshow(color_cropped_img)
plt.title("Cropped Image")
print("I have cropped the image from full size to main view size. Now, you can enjoy looking. Welcome")
plt.show()

#Rotating image to 56 degrees and Used cv2.getRotationMatrix2D() and cv2.warpAffine()
h, w = image.shape[:2]
center = (w//2, h//2)
K = cv2.getRotationMatrix2D(center, 56, 1.0)
confirm_rotate = cv2.warpAffine(image, K, (w, h))
Mm = cv2.cvtColor(confirm_rotate, cv2.COLOR_BGR2RGB)
plt.imshow(Mm)
plt.title("Rotated Image")
print("I have rotated the image 56 degrees. But there are black spaces. Welcome")
plt.show()

#Brightened the image by using np.ones and multiply with 100 to look shiny, used cv2.add to confirm effects
Bright_matrix = np.ones(image.shape, dtype='uint8')*100
brighter = cv2.add(image, Bright_matrix)
brighten_rbg = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighten_rbg)
plt.title("Brighter Image")
print("I have brightened the image to look more shiny. Now you can sun tan yourself. Welcome")
plt.show()

#Used cv2.imwrite to save into my folder, not yours, for now.
cv2.imwrite(r"Pictures\Rotated_Image.jpg", confirm_rotate)
cv2.imwrite(r"Pictures\Grey_Image.jpg", grey_img)
cv2.imwrite(r"Pictures\Cropped_Image.jpg", crop_img)
cv2.imwrite(r"Pictures\Brighter_Image.jpg", brighter)