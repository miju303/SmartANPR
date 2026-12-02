
from pathlib import Path

dataset_path = Path(r"C:\RF\dataset")

splits = ["train", "valid", "test"]

image_extensions = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}

for split in splits:

    print("\n" + "=" * 50)
    print("INSPECTING:", split.upper())
    print("=" * 50)

    image_folder = dataset_path / split / "images"
    label_folder = dataset_path / split / "labels"

    image_stems = {
        image.stem
        for image in image_folder.iterdir()
        if image.is_file()
        and image.suffix.lower() in image_extensions
    }

    label_files = list(label_folder.glob("*.txt"))

    orphan_labels = []
    empty_labels = []
    inaccessible_labels = []

    for label in label_files:

        try:
            if not label.exists():
                inaccessible_labels.append(label.name)
                continue

            if label.stem not in image_stems:
                orphan_labels.append(label.name)

            if label.stat().st_size == 0:
                empty_labels.append(label.name)

        except OSError:
            inaccessible_labels.append(label.name)

    print("\nExtra label files:", len(orphan_labels))

    for label in orphan_labels:
        print("ORPHAN:", label)

    print("\nEmpty label files:", len(empty_labels))

    for label in empty_labels:
        print("EMPTY:", label)

    print("\nInaccessible label files:", len(inaccessible_labels))

    for label in inaccessible_labels:
        print("INACCESSIBLE:", label)

print("\nISSUE INSPECTION COMPLETED!")
