
import cv2
from pathlib import Path

items = [
    (
        r"C:\D\valid\images\56b46df3-223c-42c8-a6bf-e95e5bac29cc___9214a754343030395508e104d7948167_large-jpg_jpeg.rf.dd61a13ae9236949869eead3eb97ff91.jpg",
        r"C:\D\valid\labels\56b46df3-223c-42c8-a6bf-e95e5bac29cc___9214a754343030395508e104d7948167_large-jpg_jpeg.rf.dd61a13ae9236949869eead3eb97ff91.txt",
        (0, 255, 0),
        "VALID - GREEN"
    ),
    (
        r"C:\D\test\images\fbc107b7-13d8-4a2d-b8be-7c96bd7d609c___new_9214a754343030395508e104d7948167_large-jpg_jpeg.rf.d05f83a78cae3a9201aa2559c59311a2.jpg",
        r"C:\D\test\labels\fbc107b7-13d8-4a2d-b8be-7c96bd7d609c___new_9214a754343030395508e104d7948167_large-jpg_jpeg.rf.d05f83a78cae3a9201aa2559c59311a2.txt",
        (0, 0, 255),
        "TEST - RED"
    )
]

def draw_boxes(image_path, label_path, color, title):
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(image_path)

    height, width = image.shape[:2]

    with open(label_path, "r") as file:
        for line in file:
            values = line.strip().split()
            if len(values) != 5:
                continue

            _, xc, yc, bw, bh = map(float, values)

            x1 = int((xc - bw / 2) * width)
            y1 = int((yc - bh / 2) * height)
            x2 = int((xc + bw / 2) * width)
            y2 = int((yc + bh / 2) * height)

            cv2.rectangle(image, (x1, y1), (x2, y2), color, 3)

    cv2.putText(image, title, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    return cv2.resize(image, (640, 480))

valid = draw_boxes(*items[0])
test = draw_boxes(*items[1])

combined = cv2.hconcat([valid, test])

print("Left: Validation (Green)")
print("Right: Test (Red)")
print("Press any key to close.")

cv2.imshow("Pair 3 Annotation Comparison", combined)
cv2.waitKey(0)
cv2.destroyAllWindows()
