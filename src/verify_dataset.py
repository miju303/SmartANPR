
from pathlib import Path

# Converted YOLO detection dataset
dataset_path = Path(r"C:\D")

splits = ["train", "valid", "test"]

image_extensions = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}

total_images = 0
total_labels = 0
total_standard = 0
total_polygon = 0
total_empty = 0
total_invalid = 0


for split in splits:

    print("\n" + "=" * 50)
    print("CHECKING:", split.upper())
    print("=" * 50)

    image_folder = dataset_path / split / "images"
    label_folder = dataset_path / split / "labels"

    if not image_folder.exists() or not label_folder.exists():
        print("ERROR: Image or label folder not found!")
        continue

    images = [
        image for image in image_folder.iterdir()
        if image.is_file()
        and image.suffix.lower() in image_extensions
    ]

    labels = list(label_folder.glob("*.txt"))

    image_stems = {image.stem for image in images}
    label_stems = {label.stem for label in labels}

    missing_labels = image_stems - label_stems
    extra_labels = label_stems - image_stems

    empty_labels = 0
    standard_annotations = 0
    polygon_annotations = 0
    invalid_annotations = 0

    for label in labels:

        try:
            with open(label, "r", encoding="utf-8") as file:
                lines = file.read().splitlines()

            valid_lines = [
                line for line in lines if line.strip()
            ]

            if not valid_lines:
                empty_labels += 1
                continue

            for line in valid_lines:

                parts = line.split()

                # Detection labels must have exactly 5 values
                if len(parts) != 5:
                    if len(parts) > 5 and (len(parts) - 1) % 2 == 0:
                        polygon_annotations += 1
                    else:
                        invalid_annotations += 1
                    continue

                try:
                    class_id = int(parts[0])
                    coordinates = [
                        float(value) for value in parts[1:]
                    ]

                    if class_id < 0:
                        invalid_annotations += 1
                        continue

                    if not all(
                        0 <= value <= 1
                        for value in coordinates
                    ):
                        invalid_annotations += 1
                        continue

                    x_center, y_center, width, height = coordinates

                    if width <= 0 or height <= 0:
                        invalid_annotations += 1
                        continue

                    if (
                        x_center - width / 2 < -0.000001
                        or x_center + width / 2 > 1.000001
                        or y_center - height / 2 < -0.000001
                        or y_center + height / 2 > 1.000001
                    ):
                        invalid_annotations += 1
                        continue

                    standard_annotations += 1

                except ValueError:
                    invalid_annotations += 1

        except OSError as error:
            print("Could not read:", label.name, error)
            invalid_annotations += 1

    print("Total images:", len(images))
    print("Total label files:", len(labels))
    print("Missing labels:", len(missing_labels))
    print("Extra label files:", len(extra_labels))
    print("Empty label files:", empty_labels)
    print("Standard detection annotations:", standard_annotations)
    print("Polygon annotations:", polygon_annotations)
    print("Invalid annotations:", invalid_annotations)

    total_images += len(images)
    total_labels += len(labels)
    total_standard += standard_annotations
    total_polygon += polygon_annotations
    total_empty += empty_labels
    total_invalid += invalid_annotations


print("\n" + "=" * 50)
print("FINAL DATASET SUMMARY")
print("=" * 50)

print("Total images:", total_images)
print("Total label files:", total_labels)
print("Standard detection annotations:", total_standard)
print("Polygon annotations:", total_polygon)
print("Empty label files:", total_empty)
print("Invalid annotations:", total_invalid)

print("\nDATASET VERIFICATION COMPLETED!")
