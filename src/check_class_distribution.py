
import os
from collections import Counter

DATASET_PATH = r"C:\D"
splits = ["train", "valid", "test"]

class_names = {
    0: "IndianNumberPlate"
}

for split in splits:

    label_folder = os.path.join(DATASET_PATH, split, "labels")

    class_counts = Counter()
    total_boxes = 0

    print(f"\n========== {split.upper()} CLASS DISTRIBUTION ==========")

    for filename in os.listdir(label_folder):

        if not filename.endswith(".txt"):
            continue

        label_path = os.path.join(label_folder, filename)

        with open(label_path, "r") as file:
            lines = file.readlines()

        for line in lines:

            values = line.strip().split()

            if len(values) != 5:
                continue

            class_id = int(float(values[0]))

            class_counts[class_id] += 1
            total_boxes += 1

    print("Total bounding boxes:", total_boxes)

    for class_id, count in sorted(class_counts.items()):
        class_name = class_names.get(class_id, "Unknown")
        print(f"{class_name}: {count}")

print("\nClass distribution analysis completed.")
