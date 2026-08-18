import cv2 as cv
from pathlib import Path

def read_image():
    # Current file ke same folder me image check karo
    base_dir = Path(__file__).resolve().parent
    candidate_paths = [
        base_dir / "ChatGPT Image May 6, 2026, 11_56_46 PM.png",
        base_dir / "image.png",
        base_dir / "photo.png",
        Path(r"C:\Users\HP\Downloads\ChatGPT Image May 6, 2026, 11_56_46 PM.png"),
        Path(r"C:\Users\HP\Downloads\image.png"),
    ]

    img = None
    used_path = None

    for p in candidate_paths:
        if p.exists():
            used_path = str(p)
            img = cv.imread(used_path, cv.IMREAD_COLOR)
            if img is not None:
                break

    if img is None:
        print("Image not found. Check file name/path.")
        for p in candidate_paths:
            print("Checked:", p)
        return

    print("Loaded image:", used_path)
    cv.imshow("Image", img)
    cv.waitKey(0)
    cv.destroyAllWindows()

if __name__ == "__main__":
    read_image()