
import os
from collections import Counter

DATASET_PATH = r"C:\D"
splits = ["train", "valid", "test"]

for split in splits:

    label_folder = os.path.join(DATASET_PATH, split, "labels")

    annotation_counts = Counter()
    total_images = 0

    print(f"\n========== {split.upper()} ANNOTATION DISTRIBUTION ==========")

    for filename in os.listdir(label_folder):

        if not filename.endswith(".txt"):
            continue

        label_path = os.path.join(label_folder, filename)

        with open(label_path, "r") as file:
            lines = file.readlines()

        valid_lines = [
            line for line in lines
            if len(line.strip().split()) == 5
        ]

        box_count = len(valid_lines)

        annotation_counts[box_count] += 1
        total_images += 1

    print("Total label files:", total_images)

    for box_count in sorted(annotation_counts):
        print(
            f"Images with {box_count} bounding box(es): "
            f"{annotation_counts[box_count]}"
        )

print("\nAnnotation distribution analysis completed.")
