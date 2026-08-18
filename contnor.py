import cv2

# Read image
image = cv2.imread(
    r"C:\Users\HP\Downloads\Copilot_20260703_223322.png"
)

# Check if image loaded
if image is None:
    print("Image not found! Check the file path.")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Blur the image to reduce noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Detect edges
edges = cv2.Canny(blur, 100, 200)

# Find contours
contours, hierarchy = cv2.findContours(
    edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

# Draw contours on a copy of the original image
output = image.copy()
cv2.drawContours(output, contours, -1, (0, 255, 0), 2)

# Display all images
cv2.imshow("Original", image)
cv2.imshow("Grayscale", gray)
cv2.imshow("Blur", blur)
cv2.imshow("Canny Edges", edges)
cv2.imshow("Contours", output)

print("Number of contours found:", len(contours))

cv2.waitKey(0)
cv2.destroyAllWindows()