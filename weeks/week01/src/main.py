from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    base_dir = Path(__file__).resolve().parents[1]

    print(f"OpenCV version: {cv2.__version__}")
    print(f"NumPy version: {np.__version__}")

    # Create a simple synthetic image and save it as a quick environment check.
    img = np.zeros((300, 500, 3), dtype=np.uint8)
    cv2.rectangle(img, (40, 40), (460, 260), (0, 255, 0), 3)
    cv2.putText(
        img,
        "OpenCV Ready",
        (120, 160),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    out_dir = base_dir / "outputs"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "opencv_ready.png"
    cv2.imwrite(str(out_path), img)
    print(f"Saved sample image: {out_path}")

    # Optional quick preview with matplotlib.
    plt.figure(figsize=(8, 4))
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title("OpenCV Environment Check")
    plt.axis("off")
    plt.tight_layout()
    plt.show(block=False)
    plt.pause(1)
    plt.close()


if __name__ == "__main__":
    main()
