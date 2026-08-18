import cv2

# Load the image
image = cv2.imread(r"C:\Users\HP\Downloads\robotic_arm_labeled.png")

if image is None:
    error_image = cv2.imread(r"C:\Users\HP\Downloads\error.png")

    if error_image is not None:
        cv2.imshow("Error", error_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Error image not found.")
else:
    print("Image loaded successfully")
    cv2.imshow("Robotic Arm", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()