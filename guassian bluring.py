import cv2

image = cv2.imread(r"c:\Users\HP\Downloads\Copilot_20260703_223322.png")

if image is None:
    print("Error: Could not load image.")
else:
    blurred_image = cv2.GaussianBlur(image, (3, 3), 2)
    cv2.imshow("Blurred", blurred_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
