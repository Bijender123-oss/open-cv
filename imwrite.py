import cv2

input_path = r"C:\Users\HP\Downloads\robotic_arm_labeled - Copy (2).png"
output_path = r"C:\Users\HP\Downloads\saved_image.png"

image = cv2.imread(input_path)

if image is None:
    print("Error: Could not load image")
else:
    success = cv2.imwrite(output_path, image)

    if success:
        print("Image saved successfully")
    else:
        print("Failed to save image")
    
