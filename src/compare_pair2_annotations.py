
import cv2
from pathlib import Path

# Image paths
train_image_path = Path(
    r"C:\D\train\images\car-wbs-KA01CA2555_00000_png.rf.a77df5e5fa2d2b03f8020f7a5c8dc72e.jpg"
)

valid_image_path = Path(
    r"C:\D\valid\images\car-wbs-KL01CA2555_00000_jpeg.rf.3e5ecd6cdfc9865de859e9527d3a1672.jpg"
)

# Annotation paths
train_label_path = Path(
    r"C:\D\train\labels\car-wbs-KA01CA2555_00000_png.rf.a77df5e5fa2d2b03f8020f7a5c8dc72e.txt"
)

valid_label_path = Path(
    r"C:\D\valid\labels\car-wbs-KL01CA2555_00000_jpeg.rf.3e5ecd6cdfc9865de859e9527d3a1672.txt"
)


def draw_annotation(image_path, label_path, color, title):

    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    height, width = image.shape[:2]

    with open(label_path, "r") as file:
        lines = file.readlines()

    for line in lines:
        values = line.strip().split()

        class_id = int(values[0])
        x_center, y_center, box_width, box_height = map(float, values[1:5])

        x1 = int((x_center - box_width / 2) * width)
        y1 = int((y_center - box_height / 2) * height)
        x2 = int((x_center + box_width / 2) * width)
        y2 = int((y_center + box_height / 2) * height)

        cv2.rectangle(image, (x1, y1), (x2, y2), color, 3)

    cv2.putText(
        image, title, (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX, 1,
        color, 2
    )

    return image


train_image = draw_annotation(
    train_image_path, train_label_path,
    (0, 255, 0), "TRAIN - GREEN"
)

valid_image = draw_annotation(
    valid_image_path, valid_label_path,
    (0, 0, 255), "VALID - RED"
)

# Resize both images to the same display height
display_height = 600

def resize_image(image):
    ratio = display_height / image.shape[0]
    new_width = int(image.shape[1] * ratio)
    return cv2.resize(image, (new_width, display_height))

train_image = resize_image(train_image)
valid_image = resize_image(valid_image)

combined = cv2.hconcat([train_image, valid_image])

print("Left: Train annotation (Green)")
print("Right: Validation annotation (Red)")
print("Press any key to close.")

cv2.imshow("Pair 2 Annotation Comparison", combined)
cv2.waitKey(0)
cv2.destroyAllWindows()
