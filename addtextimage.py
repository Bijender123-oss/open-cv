import cv2
image = cv2.imread(r"C:\Users\HP\Downloads\robotic_arm_labeled - Copy (2).png")
if image is None:

    print("Oops! Image not found.")
else:
   print("Image loaded successfully.")
   cv2.putText(image, "Hello, OpenCV!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

   cv2.imshow("Image with Text", image)
   cv2.waitKey(0)
   cv2.destroyAllWindows()