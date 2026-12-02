
from pathlib import Path
import hashlib

# Converted dataset location
DATASET_PATH = Path(r"C:\D")

# Image extensions to inspect
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}

# Store hashes and their image paths
seen_images = {}

total_images = 0
duplicate_count = 0

# Check all three dataset splits
splits = ["train", "valid", "test"]

for split in splits:

    image_folder = DATASET_PATH / split / "images"

    print(f"\nChecking {split.upper()} images...")

    for image_path in image_folder.iterdir():

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        total_images += 1

        # Read image as binary data
        image_data = image_path.read_bytes()

        # Generate a unique hash for the file
        image_hash = hashlib.sha256(image_data).hexdigest()

        if image_hash in seen_images:

            duplicate_count += 1

            print("\nDuplicate image found:")
            print("Original:", seen_images[image_hash])
            print("Duplicate:", image_path)

        else:
            seen_images[image_hash] = image_path

print("\n========== DUPLICATE INSPECTION SUMMARY ==========")
print("Total images checked:", total_images)
print("Duplicate images found:", duplicate_count)
print("Unique images:", len(seen_images))

print("\nInspection completed!")
