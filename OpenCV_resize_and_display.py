import cv2
image = cv2.imread('WIN_20240706_17_03_26_Pro.jpg')
cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Loaded Image', 800, 500)
cv2.imshow('Loaded Image', image)
cv2.waitKey(0)
print(f"Image Dimensions: {image.shape}")
cv2.destroyAllWindows()