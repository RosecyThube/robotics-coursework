from pathlib import Path

import cv2
import numpy as np


def main() -> None:
    image = np.full((300, 300, 3), (0, 255, 0), dtype=np.uint8)
    cv2.putText(
        image,
        "Hello Robotics!",
        (20, 150),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    output_path = Path(__file__).with_name("output.png")
    if not cv2.imwrite(str(output_path), image):
        raise OSError(f"Could not write {output_path}")
    print(f"Wrote {output_path.name} with OpenCV {cv2.__version__}")


if __name__ == "__main__":
    main()
