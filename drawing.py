import cv2
image = cv2.imread(r"C:\Users\HP\Downloads\robotic_arm_labeled - Copy (2).png")
if image is None:
    print("Oops! Image not found.")
else:
    print("Image loaded successfully.")
    pt1 = (50,100)
    pt2 = (200,300)
    color = (0, 255, 0)
    thickness = 2
    cv2.line(image, pt1, pt2, color, thickness)
    cv2.imshow("Image with Line", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()