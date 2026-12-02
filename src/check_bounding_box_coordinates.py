
import os

DATASET_PATH = r"C:\D"
splits = ["train", "valid", "test"]

total_labels = 0
total_boxes = 0
invalid_boxes = 0
invalid_files = []

for split in splits:

    label_folder = os.path.join(DATASET_PATH, split, "labels")

    print(f"\nChecking {split.upper()} labels...")

    for filename in os.listdir(label_folder):

        if not filename.endswith(".txt"):
            continue

        total_labels += 1
        label_path = os.path.join(label_folder, filename)

        with open(label_path, "r") as file:
            lines = file.readlines()

        for line_number, line in enumerate(lines, start=1):

            values = line.strip().split()

            if len(values) != 5:
                invalid_boxes += 1
                invalid_files.append(filename)
                continue

            try:
                class_id, x_center, y_center, width, height = map(float, values)
            except ValueError:
                invalid_boxes += 1
                invalid_files.append(filename)
                continue

            total_boxes += 1

            if (
                class_id != 0
                or not (0 <= x_center <= 1)
                or not (0 <= y_center <= 1)
                or not (0 < width <= 1)
                or not (0 < height <= 1)
                or x_center - width / 2 < -0.000001
                or x_center + width / 2 > 1.000001
                or y_center - height / 2 < -0.000001
                or y_center + height / 2 > 1.000001
            ):
                invalid_boxes += 1
                invalid_files.append(filename)

    print(f"Completed {split.upper()} check.")

print("\n========== BOUNDING BOX SUMMARY ==========")
print("Label files checked:", total_labels)
print("Bounding boxes checked:", total_boxes)
print("Invalid bounding boxes:", invalid_boxes)

if invalid_files:
    print("\nFiles containing invalid annotations:")
    for filename in sorted(set(invalid_files)):
        print(filename)
else:
    print("\nAll bounding boxes are valid!")
