import cv2
import numpy as np
from pathlib import Path

IMAGE_DIR = Path(r"C:\D\train\images")
LABEL_DIR = Path(r"C:\D\train\labels")


def draw_annotation(image_path, label_path, color, title):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(image_path)

    height, width = image.shape[:2]

    with open(label_path, "r") as file:
        lines = file.readlines()

    for line in lines:
        values = line.strip().split()

        if len(values) != 5:
            continue

        class_id, xc, yc, bw, bh = map(float, values)

        x1 = int((xc - bw / 2) * width)
        y1 = int((yc - bh / 2) * height)
        x2 = int((xc + bw / 2) * width)
        y2 = int((yc + bh / 2) * height)

        cv2.rectangle(image, (x1, y1), (x2, y2), color, 3)

    cv2.putText(
        image,
        title,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2
    )

    return image


def resize_height(image, target_height=500):
    scale = target_height / image.shape[0]
    new_width = int(image.shape[1] * scale)

    return cv2.resize(image, (new_width, target_height))


def main():
    print("Enter the two image filenames from C:\\D\\train\\images")

    filename1 = input("First image filename: ").strip()
    filename2 = input("Second image filename: ").strip()

    image1_path = IMAGE_DIR / filename1
    image2_path = IMAGE_DIR / filename2

    label1_path = LABEL_DIR / (Path(filename1).stem + ".txt")
    label2_path = LABEL_DIR / (Path(filename2).stem + ".txt")

    for path in [image1_path, image2_path, label1_path, label2_path]:
        if not path.is_file():
            raise FileNotFoundError(f"File not found: {path}")

    image1 = draw_annotation(
        image1_path, label1_path, (0, 255, 0), "IMAGE 1"
    )

    image2 = draw_annotation(
        image2_path, label2_path, (0, 0, 255), "IMAGE 2"
    )

    image1 = resize_height(image1)
    image2 = resize_height(image2)

    comparison = np.hstack((image1, image2))

    print("Left: Image 1 (Green bounding box)")
    print("Right: Image 2 (Red bounding box)")
    print("Press any key to close.")

    cv2.imshow("Near Duplicate Annotation Review", comparison)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()