import cv2 as cv
import os

def read_image():
    # Agar image Downloads folder me hai to exact path yahi use karo
    image_path = r"C:\Users\HP\Downloads\ChatGPT Image May 6, 2026, 11_56_46 PM.png"

    img = cv.imread(image_path)

    if img is None:
        print(f"Image not found: {image_path}")
        return

    cv.imshow("Image", img)
    cv.waitKey(0)
    cv.destroyAllWindows()

if __name__ == "__main__":
    read_image()