import cv2

def reader():
     
    image = cv2.imread('WIN_20240706_17_03_26_Pro.jpg')

    if image is None:
        print(f"Error: ERROR 404 at {image}")
        return
    else:
        print("Original image loaded successfully.")


    sizes = {
        'small': (200, 200),
        'medium': (400, 400),
        'large': (600, 600)
    }

    for size_name, dimensions in sizes.items():
        resized = cv2.resize(image, dimensions)
        cv2.imshow(f"{size_name.capitalize()} Image", resized)
    
        print("Displaying resized image. Press any key in the image windows to exit. Press s to save images.")

        key = cv2.waitKey(0)
        if key == ord('s'):
            cv2.imwrite(f"input_image_{size_name}.jpg", resized)
            print(f"Image resized to {dimensions[1]}x{dimensions[0]} pixels ({size_name}) and saved.")
        else:
            print("Image not saved")
    
    cv2.destroyAllWindows()
    print("All windows closed. Project done.")

reader()