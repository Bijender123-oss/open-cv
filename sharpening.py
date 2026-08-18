import cv2
import numpy as np
image = cv2.imread(r"c:\Users\HP\Downloads\Copilot_20260703_223322.png")
sharpen_kernel = np.array([[-1,-1,-1],[-1,9,-1],[-1,-1,-1]])
sharpened = cv2.filter2D(image, -1, sharpen_kernel)
cv2.imshow("Sharpened Image", sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()