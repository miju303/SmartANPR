
import cv2
import random
from pathlib import Path

image_folder = Path(r"C:\D\test\images")
label_folder = Path(r"C:\D\test\labels")

# Select 10 random training images
image_paths = random.sample(
    list(image_folder.glob("*.jpg")), 10
)

for image_path in image_paths:

    label_path = label_folder / (image_path.stem + ".txt")
    image = cv2.imread(str(image_path))

    if image is None or not label_path.exists():
        continue

    height, width, _ = image.shape

    with open(label_path, "r") as file:
        annotations = file.readlines()

    for annotation in annotations:
        values = annotation.strip().split()

        class_id = int(values[0])
        x_center = float(values[1]) * width
        y_center = float(values[2]) * height
        box_width = float(values[3]) * width
        box_height = float(values[4]) * height

        x1 = int(x_center - box_width / 2)
        y1 = int(y_center - box_height / 2)
        x2 = int(x_center + box_width / 2)
        y2 = int(y_center + box_height / 2)

        cv2.rectangle(
            image, (x1, y1), (x2, y2), (0, 255, 0), 2
        )

        cv2.putText(
            image, "IndianNumberPlate",
            (x1, max(y1 - 10, 15)),
            cv2.FONT_HERSHEY_SIMPLEX, 0.5,
            (0, 255, 0), 2
        )

    cv2.imshow(image_path.name, image)
    cv2.waitKey(0)

cv2.destroyAllWindows()
