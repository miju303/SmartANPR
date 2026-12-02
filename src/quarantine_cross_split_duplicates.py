
from pathlib import Path
import shutil

DATASET_PATH = Path(r"C:\D")
BACKUP_PATH = DATASET_PATH / "duplicate_review"
QUARANTINE_PATH = DATASET_PATH / "quarantine"

duplicates = [
    {
        "split": "valid",
        "filename": "3f677265-d5fa-439f-be23-feaacce22c49___3e7fd381-0ae5-4421-8a70-279ee0ec1c61_848126147_2_1080x720_nissan-terrano-xl-d-plus-2014-diesel-upload-photos_jpg.rf.58959ee899e1f1bae03bdee29ccda672.jpg"
    },
    {
        "split": "valid",
        "filename": "car-wbs-KL01CA2555_00000_jpeg.rf.3e5ecd6cdfc9865de859e9527d3a1672.jpg"
    },
    {
        "split": "test",
        "filename": "fbc107b7-13d8-4a2d-b8be-7c96bd7d609c___new_9214a754343030395508e104d7948167_large-jpg_jpeg.rf.d05f83a78cae3a9201aa2559c59311a2.jpg"
    }
]

moved_count = 0

for item in duplicates:

    split = item["split"]
    filename = item["filename"]

    image_source = DATASET_PATH / split / "images" / filename
    label_name = Path(filename).stem + ".txt"
    label_source = DATASET_PATH / split / "labels" / label_name

    # Confirm backup copies exist first
    backup_image = BACKUP_PATH / split / "images" / filename
    backup_label = BACKUP_PATH / split / "labels" / label_name

    quarantine_image = QUARANTINE_PATH / split / "images" / filename
    quarantine_label = QUARANTINE_PATH / split / "labels" / label_name

    print("\nChecking:", filename)

    if not backup_image.is_file() or not backup_label.is_file():
        print("Backup missing. Nothing moved.")
        continue

    if not image_source.is_file() or not label_source.is_file():
        print("Original image or label missing. Nothing moved.")
        continue

    if quarantine_image.exists() or quarantine_label.exists():
        print("Quarantine destination already exists. Nothing moved.")
        continue

    quarantine_image.parent.mkdir(parents=True, exist_ok=True)
    quarantine_label.parent.mkdir(parents=True, exist_ok=True)

    shutil.move(str(image_source), str(quarantine_image))
    shutil.move(str(label_source), str(quarantine_label))

    moved_count += 1
    print("Image and label moved to quarantine.")

print("\n========== QUARANTINE SUMMARY ==========")
print("Image-label pairs moved:", moved_count)
print("Backup copies remain in:", BACKUP_PATH)
print("Quarantine location:", QUARANTINE_PATH)
print("No files permanently deleted.")
