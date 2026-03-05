from pathlib import Path

import cv2
import numpy as np


def main() -> None:
    base_dir = Path(__file__).resolve().parents[1]
    out_dir = base_dir / "outputs"
    out_dir.mkdir(exist_ok=True)

    img = np.zeros((240, 360, 3), dtype=np.uint8)
    cv2.putText(img, "weekXX", (95, 130), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2)

    out_path = out_dir / "result.png"
    cv2.imwrite(str(out_path), img)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
