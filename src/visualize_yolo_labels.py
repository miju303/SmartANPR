
import cv2
import numpy as np
from pathlib import Path

# Dataset paths
dataset_path = Path("data/week2/raw/indian_number_plate_v3")

image_folder = dataset_path / "train/images"
label_folder = dataset_path / "train/labels"

# Supported image formats
extensions = ["*.jpg", "*.jpeg", "*.png", "*.bmp", "*.webp"]

image_files = []

for ext in extensions:
    image_files.extend(image_folder.glob(ext))

image_files = sorted(image_files)[:10]

print("Total images selected:", len(image_files))

for image_file in image_files:

    print("\nInspecting:", image_file.name)

    label_file = label_folder / (image_file.stem + ".txt")

    image = cv2.imread(str(image_file))

    if image is None:
        print("Unable to read image")
        continue

    height, width = image.shape[:2]

    if not label_file.exists():
        print("Label file missing")
        continue

    with open(label_file, "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    if not lines:
        print("Empty label file")
        continue

    box_count = 0

    for line in lines:

        values = line.split()

        class_id = int(values[0])
        coordinates = list(map(float, values[1:]))

        # Standard YOLO detection format
        if len(coordinates) == 4:

            xc, yc, bw, bh = coordinates

            xc *= width
            yc *= height
            bw *= width
            bh *= height

            x1 = int(xc - bw / 2)
            y1 = int(yc - bh / 2)
            x2 = int(xc + bw / 2)
            y2 = int(yc + bh / 2)

            cv2.rectangle(
                image, (x1, y1), (x2, y2),
                (0, 255, 0), 2
            )

            print("Standard bounding box found")

        # YOLO polygon / segmentation format
        elif len(coordinates) >= 6 and len(coordinates) % 2 == 0:

            points = []

            for i in range(0, len(coordinates), 2):
                x = int(coordinates[i] * width)
                y = int(coordinates[i + 1] * height)
                points.append([x, y])

            points = np.array(points, dtype=np.int32)

            # Draw polygon
            cv2.polylines(
                image, [points], True,
                (0, 255, 0), 2
            )

            # Draw enclosing bounding rectangle
            x, y, w, h = cv2.boundingRect(points)

            cv2.rectangle(
                image, (x, y), (x + w, y + h),
                (255, 0, 0), 2
            )

            print("Polygon annotation found")

        else:
            print("Invalid annotation format")
            continue

        box_count += 1

    print("Annotations visualized:", box_count)

    cv2.imshow("YOLO Dataset Inspection", image)
    cv2.waitKey(0)

cv2.destroyAllWindows()

print("\nInspection completed!")
