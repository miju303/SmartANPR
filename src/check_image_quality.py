
import cv2
import os

DATASET_PATH = r"C:\D"
splits = ["train", "valid", "test"]

total_images = 0
dimension_counts = {}
channel_counts = {}

for split in splits:

    image_folder = os.path.join(DATASET_PATH, split, "images")

    print(f"\nChecking {split.upper()} images...")

    for filename in os.listdir(image_folder):

        image_path = os.path.join(image_folder, filename)
        image = cv2.imread(image_path)

        if image is None:
            continue

        height, width, channels = image.shape

        total_images += 1

        dimensions = (width, height)
        dimension_counts[dimensions] = dimension_counts.get(dimensions, 0) + 1

        channel_counts[channels] = channel_counts.get(channels, 0) + 1

print("\n========== IMAGE DIMENSION SUMMARY ==========")

print("Total readable images:", total_images)

print("\nImage dimensions (Width x Height):")

for dimensions, count in sorted(dimension_counts.items()):
    print(f"{dimensions}: {count} images")

print("\nColour channel distribution:")

for channels, count in sorted(channel_counts.items()):
    print(f"{channels} channels: {count} images")
