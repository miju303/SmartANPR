
import os

DATASET_PATH = r"C:\D"
splits = ["train", "valid", "test"]

image_extensions = (".jpg", ".jpeg", ".png", ".bmp")

total_images = 0
total_labels = 0
missing_labels = []
missing_images = []

for split in splits:

    image_folder = os.path.join(DATASET_PATH, split, "images")
    label_folder = os.path.join(DATASET_PATH, split, "labels")

    print(f"\n========== {split.upper()} MATCHING CHECK ==========")

    image_names = {
        os.path.splitext(filename)[0]
        for filename in os.listdir(image_folder)
        if filename.lower().endswith(image_extensions)
    }

    label_names = {
        os.path.splitext(filename)[0]
        for filename in os.listdir(label_folder)
        if filename.lower().endswith(".txt")
    }

    total_images += len(image_names)
    total_labels += len(label_names)

    missing_label_names = image_names - label_names
    missing_image_names = label_names - image_names

    print("Images:", len(image_names))
    print("Labels:", len(label_names))
    print("Missing labels:", len(missing_label_names))
    print("Missing images:", len(missing_image_names))

    missing_labels.extend(
        f"{split}/{name}" for name in sorted(missing_label_names)
    )

    missing_images.extend(
        f"{split}/{name}" for name in sorted(missing_image_names)
    )

print("\n========== FINAL SUMMARY ==========")
print("Total images:", total_images)
print("Total labels:", total_labels)
print("Images without labels:", len(missing_labels))
print("Labels without images:", len(missing_images))

if not missing_labels and not missing_images:
    print("\nAll images and labels match!")
else:
    print("\nMismatches found. Review the filenames above.")
    print("Images without labels:", missing_labels)
    print("Labels without images:", missing_images)
