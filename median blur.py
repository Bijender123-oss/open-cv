import cv2
image = cv2.imread(r"c:\Users\HP\Downloads\Copilot_20260703_223322.png")
blurred = cv2.medianBlur(image,11)
cv2.imshow("Median Blurred Image", blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()
