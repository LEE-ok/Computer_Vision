import cv2 as cv
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
IMG_PATH = BASE_DIR / "data" / "raw" / "soccer.jpg"

img = cv.imread(str(IMG_PATH))

if img is None:
    print(f"이미지를 불러올 수 없습니다: {IMG_PATH}")
    sys.exit(1)

cv.imshow("Display window", img)
print(img[0, 0, 0], img[0, 0, 1], img[0, 0, 2])

cv.waitKey(0)
cv.destroyAllWindows()
