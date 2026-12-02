
import cv2
import os
import random

# Dataset paths
image_dir = r"C:\D\train\images"
label_dir = r"C:\D\train\labels"

# Store image paths containing small bounding boxes
small_images = []

# Find images containing small number plates
for label_file in os.listdir(label_dir):

    if not label_file.endswith(".txt"):
        continue

    label_path = os.path.join(label_dir, label_file)

    with open(label_path, "r") as file:
        lines = file.readlines()

    for line in lines:

        values = line.strip().split()

        if len(values) != 5:
            continue

        class_id, x_center, y_center, width, height = map(float, values)

        bbox_area = width * height

        # Same threshold used in the original analysis
        if bbox_area < 0.01:

            image_name = os.path.splitext(label_file)[0]

            for extension in [".jpg", ".jpeg", ".png"]:

                image_path = os.path.join(
                    image_dir,
                    image_name + extension
                )

                if os.path.exists(image_path):
                    small_images.append(image_path)
                    break

            break

# Remove duplicate image paths
small_images = list(dict.fromkeys(small_images))

print("\n========== SMALL BOUNDING BOX INSPECTION ==========")
print("Images containing small number plates:", len(small_images))

# Randomly select up to 10 images
selected_images = random.sample(
    small_images,
    min(10, len(small_images))
)

# Display selected images
for image_path in selected_images:

    image = cv2.imread(image_path)

    if image is None:
        print("Unable to read:", image_path)
        continue

    image_height, image_width = image.shape[:2]

    label_file = os.path.splitext(
        os.path.basename(image_path)
    )[0] + ".txt"

    label_path = os.path.join(label_dir, label_file)

    with open(label_path, "r") as file:
        lines = file.readlines()

    # Draw small bounding boxes
    for line in lines:

        values = line.strip().split()

        if len(values) != 5:
            continue

        class_id, x_center, y_center, width, height = map(float, values)

        bbox_area = width * height

        if bbox_area < 0.01:

            x1 = int((x_center - width / 2) * image_width)
            y1 = int((y_center - height / 2) * image_height)
            x2 = int((x_center + width / 2) * image_width)
            y2 = int((y_center + height / 2) * image_height)

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                image,
                "Small Number Plate",
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                1
            )

    # Resize for display
    display_image = cv2.resize(image, (640, 640))

    cv2.imshow("Small Bounding Box Inspection", display_image)

    print("\nCurrently viewing:", os.path.basename(image_path))
    print("Press any key to view the next image.")

    cv2.waitKey(0)

# Close all image windows
cv2.destroyAllWindows()

print("\nSmall bounding-box inspection completed!")
