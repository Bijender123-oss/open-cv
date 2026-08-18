import cv2
img = cv2.imread(r"c:\Users\HP\Downloads\Copilot_20260703_223322.png", cv2.IMREAD_GRAYSCALE)
ret, thresh1 = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
cv2.imshow("Original", img)
cv2.imshow("Thresholded image", thresh1)
cv2.waitKey(0)
cv2.destroyAllWindows(1)