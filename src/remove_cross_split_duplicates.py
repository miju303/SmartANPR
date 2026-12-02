
from pathlib import Path
import shutil

DATASET_PATH = Path(r"C:\D")
REVIEW_PATH = DATASET_PATH / "duplicate_review"

# Keep the copy in the earlier split.
# Copy the suspected duplicate from the later split.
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

copied_count = 0

for item in duplicates:

    split = item["split"]
    filename = item["filename"]

    image_source = DATASET_PATH / split / "images" / filename

    label_filename = Path(filename).stem + ".txt"
    label_source = DATASET_PATH / split / "labels" / label_filename

    image_destination = REVIEW_PATH / split / "images" / filename
    label_destination = REVIEW_PATH / split / "labels" / label_filename

    print("\nChecking:", filename)

    if not image_source.exists():
        print("Image not found. Skipping.")
        continue

    if not label_source.exists():
        print("Matching label not found. Skipping.")
        continue

    # Create review folders
    image_destination.parent.mkdir(parents=True, exist_ok=True)
    label_destination.parent.mkdir(parents=True, exist_ok=True)

    # Copy image and corresponding YOLO label
    shutil.copy2(image_source, image_destination)
    shutil.copy2(label_source, label_destination)

    copied_count += 1
    print("Image copied:", image_destination)
    print("Label copied:", label_destination)

print("\n========== REVIEW COPY SUMMARY ==========")
print("Duplicate candidates copied:", copied_count)
print("Original dataset files remain untouched.")
print("Review folder:", REVIEW_PATH)
