
import os
import cv2
from collections import Counter

DATASET_PATH = r"C:\D"
splits = ["train", "valid", "test"]

image_extensions = (".jpg", ".jpeg", ".png", ".bmp")
tolerance = 0.000001

grand_total_images = 0
grand_total_labels = 0
grand_total_boxes = 0
grand_corrupted = 0
grand_invalid = 0

for split in splits:

    image_folder = os.path.join(DATASET_PATH, split, "images")
    label_folder = os.path.join(DATASET_PATH, split, "labels")

    readable = 0
    corrupted = 0
    label_count = 0
    box_count = 0
    invalid_count = 0

    dimensions = Counter()
    classes = Counter()
    boxes_per_image = Counter()

    image_names = [
        name for name in os.listdir(image_folder)
        if name.lower().endswith(image_extensions)
    ]

    for filename in image_names:

        image_path = os.path.join(image_folder, filename)
        image = cv2.imread(image_path)

        if image is None:
            corrupted += 1
        else:
            readable += 1
            height, width, channels = image.shape
            dimensions[(width, height)] += 1

    for filename in os.listdir(label_folder):

        if not filename.endswith(".txt"):
            continue

        label_count += 1
        label_path = os.path.join(label_folder, filename)

        with open(label_path, "r") as file:
            lines = file.readlines()

        image_box_count = 0

        for line in lines:

            values = line.strip().split()

            if len(values) != 5:
                invalid_count += 1
                continue

            try:
                class_id, x, y, w, h = map(float, values)
            except ValueError:
                invalid_count += 1
                continue

            image_box_count += 1
            box_count += 1
            classes[class_id] += 1

            if (
                class_id != 0
                or not (0 <= x <= 1)
                or not (0 <= y <= 1)
                or not (0 < w <= 1)
                or not (0 < h <= 1)
                or x - w / 2 < -tolerance
                or x + w / 2 > 1 + tolerance
                or y - h / 2 < -tolerance
                or y + h / 2 > 1 + tolerance
            ):
                invalid_count += 1

        boxes_per_image[image_box_count] += 1

    print(f"\n========== {split.upper()} SUMMARY ==========")
    print("Images:", len(image_names))
    print("Readable images:", readable)
    print("Corrupted images:", corrupted)
    print("Label files:", label_count)
    print("Bounding boxes:", box_count)
    print("Invalid annotations:", invalid_count)

    print("Image dimensions:", dict(dimensions))
    print("Class distribution:", dict(classes))
    print("Annotations per image:", dict(boxes_per_image))

    grand_total_images += len(image_names)
    grand_total_labels += label_count
    grand_total_boxes += box_count
    grand_corrupted += corrupted
    grand_invalid += invalid_count

print("\n========== OVERALL DATASET SUMMARY ==========")
print("Total images:", grand_total_images)
print("Total label files:", grand_total_labels)
print("Total bounding boxes:", grand_total_boxes)
print("Corrupted images:", grand_corrupted)
print("Invalid annotations:", grand_invalid)

print("\nDataset summary report completed.")
