import cv2
import matplotlib.pyplot as plt
#width: 1280
image = cv2.imread(r'C:\users\aniru\OneDrive\Documents\Sourish\Documents\Codingal\Pictures\WIN_20240706_17_03_26_Pro.jpg')

cv2.arrowedLine(image, (1261, 690), (6, 690), (255, 43, 56), 3, tipLength=0.03)
cv2.arrowedLine(image, (7, 690), (1279, 690), (255, 44, 56), 3, tipLength=0.03)

cv2.putText(image, 'Width = 1280 px', (325, 655), cv2.FONT_HERSHEY_COMPLEX, 1.25, (255, 44, 56), 5, cv2.LINE_AA)

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

plt.imshow(image_rgb)
plt.title("Bi-Directional Arrows indicating the width of the picture")
plt.axis('off')
plt.show()
cv2.imwrite("Geometry_Width_Measure_Using_Bi-Directional_Arrows.jpg", image)