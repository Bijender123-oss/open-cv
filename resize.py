import cv2
image = cv2.imread(r"C:\Users\HP\Downloads\robotic_arm_labeled.png")
if image is None:
    print("error: image not found")
else:
    print("image loaded successfully")

    resized_image = cv2.resize(image, (800, 600))
    cv2.imshow("Original Image", image)
    cv2.imshow("Resized Image", resized_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()