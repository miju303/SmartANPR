
import os
from collections import Counter

DATASET_PATH = r"C:\Users\mijua\SmartANPR\data\week2\raw\indian_number_plate_v3"
splits = ["train", "valid", "test"]

def read_annotation(label_path):
    """Read annotations, including Windows long paths."""
    long_path = "\\\\?\\" + os.path.abspath(label_path)

    with open(long_path, "r", encoding="utf-8") as file:
        return file.readlines()


for split in splits:

    label_folder = os.path.join(DATASET_PATH, split, "labels")

    annotation_counts = Counter()
    detection_rows = 0
    polygon_rows = 0
    invalid_rows = 0
    unreadable_files = 0
    total_files = 0

    print(f"\n========== {split.upper()} ANNOTATION DISTRIBUTION ==========")

    for filename in os.listdir(label_folder):

        if not filename.endswith(".txt"):
            continue

        total_files += 1
        label_path = os.path.join(label_folder, filename)

        try:
            lines = read_annotation(label_path)
        except (OSError, UnicodeError) as error:
            unreadable_files += 1
            print(f"Unreadable: {filename} | {error}")
            continue

        image_objects = 0

        for line in lines:
            values = line.strip().split()

            if not values:
                continue

            try:
                numbers = [float(value) for value in values]

                if numbers[0] != 0:
                    invalid_rows += 1
                    continue

                if len(numbers) == 5:
                    detection_rows += 1
                    image_objects += 1

                elif len(numbers) >= 7 and (len(numbers) - 1) % 2 == 0:
                    polygon_rows += 1
                    image_objects += 1

                else:
                    invalid_rows += 1

            except ValueError:
                invalid_rows += 1

        annotation_counts[image_objects] += 1

    print("Total label files:", total_files)
    print("Detection annotation rows:", detection_rows)
    print("Polygon annotation rows:", polygon_rows)
    print("Invalid annotation rows:", invalid_rows)
    print("Unreadable files:", unreadable_files)

    for object_count in sorted(annotation_counts):
        print(
            f"Images with {object_count} annotated object(s): "
            f"{annotation_counts[object_count]}"
        )

print("\nRaw dataset annotation analysis completed.")
