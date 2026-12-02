
from pathlib import Path
import cv2
import numpy as np

image_path = Path(
    r"C:\D\train\images\car-wbs-GJ05JH2501_00000_jpg.rf.8849a5b00037ef295c904f2b0322a034.jpg"
)

train_label = Path(
    r"C:\D\train\labels\car-wbs-GJ05JH2501_00000_jpg.rf.8849a5b00037ef295c904f2b0322a034.txt"
)

valid_label = Path(
    r"C:\D\valid\labels\3f677265-d5fa-439f-be23-feaacce22c49___3e7fd381-0ae5-4421-8a70-279ee0ec1c61_848126147_2_1080x720_nissan-terrano-xl-d-plus-2014-diesel-upload-photos_jpg.rf.58959ee899e1f1bae03bdee29ccda672.txt"
)

image = cv2.imread(str(image_path))

if image is None:
    raise FileNotFoundError("Could not load image.")

height, width = image.shape[:2]


def draw_box(image, label_path, color, title):

    values = label_path.read_text().strip().split()

    class_id, xc, yc, bw, bh = map(float, values)

    x1 = int((xc - bw / 2) * width)
    y1 = int((yc - bh / 2) * height)
    x2 = int((xc + bw / 2) * width)
    y2 = int((yc + bh / 2) * height)

    output = image.copy()

    cv2.rectangle(output, (x1, y1), (x2, y2), color, 3)
    cv2.putText(
        output, title, (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2
    )

    return output


train_view = draw_box(
    image, train_label, (0, 255, 0), "TRAIN ANNOTATION"
)

valid_view = draw_box(
    image, valid_label, (0, 0, 255), "VALIDATION ANNOTATION"
)

# Resize both views for display
def resize_view(img):
    scale = min(600 / width, 450 / height)
    return cv2.resize(img, (int(width * scale), int(height * scale)))

train_view = resize_view(train_view)
valid_view = resize_view(valid_view)

comparison = np.hstack((train_view, valid_view))

cv2.imshow("Bounding Box Comparison", comparison)

print("Left: Train annotation (Green)")
print("Right: Validation annotation (Red)")
print("Press any key to close.")

cv2.waitKey(0)
cv2.destroyAllWindows()
