
from pathlib import Path
import shutil

# Original Roboflow dataset
source_path = Path(r"C:\RF\dataset")

# New converted dataset
output_path = Path(r"C:\D")

splits = ["train", "valid", "test"]

image_extensions = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}


# Windows long-path support
def windows_long_path(path):

    path = str(Path(path).resolve())

    if not path.startswith("\\\\?\\"):
        path = "\\\\?\\" + path

    return path


def convert_label_line(line):

    parts = line.split()

    if not parts:
        return None, "empty"

    class_id = int(float(parts[0]))

    # Standard YOLO detection format
    if len(parts) == 5:

        coordinates = [
            float(value) for value in parts[1:]
        ]

        if not all(0 <= value <= 1 for value in coordinates):
            raise ValueError("Coordinates outside 0-1 range")

        return line, "standard"

    # Polygon format
    if len(parts) >= 7 and (len(parts) - 1) % 2 == 0:

        coordinates = [
            float(value) for value in parts[1:]
        ]

        if not all(0 <= value <= 1 for value in coordinates):
            raise ValueError("Polygon coordinates outside 0-1 range")

        x_values = coordinates[0::2]
        y_values = coordinates[1::2]

        x_min = min(x_values)
        x_max = max(x_values)

        y_min = min(y_values)
        y_max = max(y_values)

        width = x_max - x_min
        height = y_max - y_min

        if width <= 0 or height <= 0:
            raise ValueError("Invalid polygon dimensions")

        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2

        converted = (
            f"{class_id} "
            f"{x_center:.6f} "
            f"{y_center:.6f} "
            f"{width:.6f} "
            f"{height:.6f}"
        )

        return converted, "polygon"

    raise ValueError(
        f"Unsupported annotation format: {line}"
    )


# Check source dataset
if not source_path.exists():
    raise SystemExit(
        f"Source dataset not found: {source_path}"
    )

# Avoid overwriting an existing output folder
if output_path.exists():
    raise SystemExit(
        f"Output folder already exists: {output_path}\n"
        "Please inspect it before running again."
    )


total_standard = 0
total_polygons = 0
total_empty = 0
total_images = 0


for split in splits:

    print("\n" + "=" * 50)
    print("CONVERTING:", split.upper())
    print("=" * 50)

    source_images = source_path / split / "images"
    source_labels = source_path / split / "labels"

    output_images = output_path / split / "images"
    output_labels = output_path / split / "labels"

    output_images.mkdir(parents=True)
    output_labels.mkdir(parents=True)

    images = [
        image for image in source_images.iterdir()
        if image.is_file()
        and image.suffix.lower() in image_extensions
    ]

    image_stems = {image.stem for image in images}

    label_stems = {
        label.stem
        for label in source_labels.glob("*.txt")
    }

    if image_stems != label_stems:
        raise RuntimeError(
            f"Image-label mismatch in {split}. "
            "Conversion stopped."
        )

    split_standard = 0
    split_polygons = 0
    split_empty = 0

    for index, image in enumerate(images, start=1):

        label_file = source_labels / (image.stem + ".txt")

        # Copy image using Windows long-path support
        shutil.copy2(
            windows_long_path(image),
            windows_long_path(output_images / image.name)
        )

        # Read original annotation
        with open(
            windows_long_path(label_file),
            "r",
            encoding="utf-8"
        ) as file:

            original_lines = file.read().splitlines()

        converted_lines = []

        for line in original_lines:

            if not line.strip():
                continue

            converted, annotation_type = convert_label_line(line)

            if converted is not None:
                converted_lines.append(converted)

            if annotation_type == "standard":
                split_standard += 1

            elif annotation_type == "polygon":
                split_polygons += 1

        if not converted_lines:
            split_empty += 1

        # Write converted label
        output_label = output_labels / label_file.name

        with open(
            windows_long_path(output_label),
            "w",
            encoding="utf-8"
        ) as file:

            file.write("\n".join(converted_lines))

        if index % 200 == 0:
            print(f"Processed {index}/{len(images)} images")

    total_images += len(images)

    total_standard += split_standard
    total_polygons += split_polygons
    total_empty += split_empty

    print("\nImages copied:", len(images))
    print("Standard annotations:", split_standard)
    print("Polygon annotations converted:", split_polygons)
    print("Empty labels:", split_empty)


# Create YOLO detection configuration
yaml_content = """train: train/images
val: valid/images
test: test/images

nc: 1
names: ['IndianNumberPlate']

license: CC BY 4.0
source: https://universe.roboflow.com/quobotic/indian-number-plate
"""

yaml_path = output_path / "data.yaml"

with open(
    windows_long_path(yaml_path),
    "w",
    encoding="utf-8"
) as file:

    file.write(yaml_content)


print("\n" + "=" * 50)
print("CONVERSION COMPLETED")
print("=" * 50)

print("Total images copied:", total_images)
print("Standard annotations preserved:", total_standard)
print("Polygon annotations converted:", total_polygons)
print("Empty label files preserved:", total_empty)
print("Output dataset:", output_path)
