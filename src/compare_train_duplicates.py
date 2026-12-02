
import cv2
import numpy as np

# Image paths
image1_path = r"C:\D\train\images\377b225b-e978-4e7c-8e5e-f10d8effc336___Maruti-Suzuki-Ignis-Rear-view-94486-jpg_jpeg.rf.d6ecae4c72506e42472e9c000be4f13e.jpg"

image2_path = r"C:\D\train\images\51d58875-0bdc-4488-84d9-8b7ad5883863___new_Maruti-Suzuki-Ignis-Rear-view-94486-jpg_jpeg.rf.050deb246ee776782c5f81558c858bdb.jpg"

# Annotation paths
label1_path = r"C:\D\train\labels\377b225b-e978-4e7c-8e5e-f10d8effc336___Maruti-Suzuki-Ignis-Rear-view-94486-jpg_jpeg.rf.d6ecae4c72506e42472e9c000be4f13e.txt"

label2_path = r"C:\D\train\labels\51d58875-0bdc-4488-84d9-8b7ad5883863___new_Maruti-Suzuki-Ignis-Rear-view-94486-jpg_jpeg.rf.050deb246ee776782c5f81558c858bdb.txt"


def draw_annotation(image_path, label_path, color, title):

    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(image_path)

    height, width = image.shape[:2]

    with open(label_path, "r") as file:
        values = file.readline().split()

    class_id, x_center, y_center, box_width, box_height = map(float, values)

    x_center *= width
    y_center *= height
    box_width *= width
    box_height *= height

    x1 = int(x_center - box_width / 2)
    y1 = int(y_center - box_height / 2)
    x2 = int(x_center + box_width / 2)
    y2 = int(y_center + box_height / 2)

    cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)

    cv2.putText(
        image,
        title,
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        color,
        2
    )

    return image


# Green = Image 1
image1 = draw_annotation(
    image1_path, label1_path, (0, 255, 0), "Image 1 - Green"
)

# Red = Image 2
image2 = draw_annotation(
    image2_path, label2_path, (0, 0, 255), "Image 2 - Red"
)

# Display side by side
comparison = np.hstack((image1, image2))

cv2.imshow("Bounding Box Comparison", comparison)

print("Left: Image 1 (Green)")
print("Right: Image 2 (Red)")
print("Press any key to close.")

cv2.waitKey(0)
cv2.destroyAllWindows()
