import cv2

image = cv2.imread(r"C:\Users\HP\Downloads\robotic_arm_labeled - Copy (2).png")

if image is not None:
    cv2.rectangle(image, (100, 100), (300, 250), (0, 255, 0), -1)

    cv2.imshow("Filled Rectangle", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()