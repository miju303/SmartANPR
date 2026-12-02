
from pathlib import Path
import shutil

DATASET_PATH = Path(r"C:\D")
QUARANTINE_PATH = DATASET_PATH / "quarantine"

splits = ["valid", "test"]

restored_images = 0
restored_labels = 0

for split in splits:

    quarantine_images = QUARANTINE_PATH / split / "images"
    quarantine_labels = QUARANTINE_PATH / split / "labels"

    if not quarantine_images.exists():
        continue

    for image_path in quarantine_images.iterdir():

        if not image_path.is_file():
            continue

        label_path = quarantine_labels / (image_path.stem + ".txt")

        original_image = DATASET_PATH / split / "images" / image_path.name
        original_label = DATASET_PATH / split / "labels" / label_path.name

        if not label_path.is_file():
            print("Missing label. Skipping:", image_path.name)
            continue

        if original_image.exists() or original_label.exists():
            print("Destination already exists. Skipping:", image_path.name)
            continue

        shutil.move(str(image_path), str(original_image))
        shutil.move(str(label_path), str(original_label))

        restored_images += 1
        restored_labels += 1

print("\n========== RESTORATION SUMMARY ==========")
print("Images restored:", restored_images)
print("Labels restored:", restored_labels)
print("Quarantine files remaining:", sum(
    1 for p in QUARANTINE_PATH.rglob("*") if p.is_file()
))
