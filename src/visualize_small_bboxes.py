
import cv2
import os
import random

image_dir = r"C:\D\train\images"
label_dir = r"C:\D\train\labels"

small_images = []

# Find images containing at least one small bounding box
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

        if width * height < 0.01:

            image_name = os.path.splitext(label_file)[0]

            for extension in [".jpg", ".jpeg", ".png"]:

                image_path = os.path.join(
                    image_dir, image_name + extension
                )

                if os.path.exists(image_path):
                    small_images.append(image_path)
                    break

            break

# Remove duplicate paths
small_images = list(dict.fromkeys(small_images))

print("Images containing small boxes:", len(small_images))

# Select 10 images
selected_images = random.sample(
    small_images,
    min(10, len(small_images))
)

for image_path in selected_images:

    image = cv2.imread(image_path)

    if image is None:
        continue

    image_height, image_width = image.shape[:2]

    label_file = os.path.splitext(
        os.path.basename(image_path)
    )[0] + ".txt"

    label_path = os.path.join(label_dir, label_file)

    small_count = 0
    medium_count = 0
    large_count = 0

    with open(label_path, "r") as file:
        lines = file.readlines()

    # Draw ALL bounding boxes
    for line in lines:

        values = line.strip().split()

        if len(values) != 5:
            continue

        class_id, x_center, y_center, width, height = map(float, values)

        area = width * height

        if area < 0.01:
            color = (0, 255, 0)
            size_name = "Small"
            small_count += 1

        elif area < 0.10:
            color = (255, 0, 0)
            size_name = "Medium"
            medium_count += 1

        else:
            color = (0, 0, 255)
            size_name = "Large"
            large_count += 1

        x1 = int((x_center - width / 2) * image_width)
        y1 = int((y_center - height / 2) * image_height)
        x2 = int((x_center + width / 2) * image_width)
        y2 = int((y_center + height / 2) * image_height)

        cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)

        cv2.putText(
            image,
            size_name,
            (x1, max(y1 - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            1
        )

    display_image = cv2.resize(image, (960, 640))

    print("\nImage:", os.path.basename(image_path))
    print("Small:", small_count)
    print("Medium:", medium_count)
    print("Large:", large_count)
    print("Press any key to continue.")

    cv2.imshow("All Bounding Boxes", display_image)
    cv2.waitKey(0)

cv2.destroyAllWindows()

print("\nInspection completed!")
