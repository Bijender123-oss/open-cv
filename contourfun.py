import cv2
image = cv2.imread("c:\\Users\\HP\\Downloads\\Copilot_20260703_223322.png")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)[1]
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(image, contours, -1, (0, 255, 0), 2)
for contour in contours:
    approx = cv2.approxPolyDP(contour, 0.01 * cv2.arcLength(contour, True), True)
    corners= len(approx) 
    if corners == 3:
        shape_name = "Triangle"
    elif corners == 4:
        shape_name = "Quadrilateral"
    elif corners == 5:
        shape_name = "Pentagon"
    elif corners == 6:
        shape_name = "Hexagon"
    else:
        shape_name = "Circle"
        cv2.drawContours(image, [approx], 0, (0, 0, 255), 2)
        x = approx.ravel()[0]
        y = approx.ravel()[1] - 10
        cv2.putText(image, shape_name, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        

    cv2.imshow("Contours", image)
cv2.waitKey(0)
cv2.destroyAllWindows()