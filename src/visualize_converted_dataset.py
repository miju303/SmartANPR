
from pathlib import Path
import cv2

# Converted dataset location
dataset_path = Path(r"C:\D")

# Select which split to inspect
split = "test"

image_folder = dataset_path / split / "images"
label_folder = dataset_path / split / "labels"

image_extensions = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}

# Display the first 15 images
images = sorted([
    image for image in image_folder.iterdir()
    if image.is_file()
    and image.suffix.lower() in image_extensions
])

print("Total images available:", len(images))
print("Displaying first 15 images")

for index, image_path in enumerate(images[:15], start=1):

    image = cv2.imread(str(image_path))

    if image is None:
        print("Could not read:", image_path.name)
        continue

    height, width = image.shape[:2]

    label_path = label_folder / (image_path.stem + ".txt")

    if label_path.exists():

        with open(label_path, "r", encoding="utf-8") as file:
            lines = file.read().splitlines()

        for line in lines:

            if not line.strip():
                continue

            parts = line.split()

            if len(parts) != 5:
                print("Unexpected annotation:", image_path.name)
                continue

            class_id = int(parts[0])

            x_center = float(parts[1])
            y_center = float(parts[2])
            box_width = float(parts[3])
            box_height = float(parts[4])

            # Convert normalized coordinates to pixels
            x_center = int(x_center * width)
            y_center = int(y_center * height)

            box_width = int(box_width * width)
            box_height = int(box_height * height)

            x1 = int(x_center - box_width / 2)
            y1 = int(y_center - box_height / 2)

            x2 = int(x_center + box_width / 2)
            y2 = int(y_center + box_height / 2)

            # Draw bounding box
            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                image,
                "Number Plate",
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

    # Resize only for display
    display_image = cv2.resize(
        image,
        (800, 600)
    )

    print(f"Showing image {index}: {image_path.name}")

    cv2.imshow("Converted YOLO Detection Labels", display_image)

    key = cv2.waitKey(0)

    if key == 27:  # ESC key
        break

cv2.destroyAllWindows()

print("\nVisual inspection completed!")
