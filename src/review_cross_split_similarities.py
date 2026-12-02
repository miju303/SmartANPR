
import cv2
from pathlib import Path
import numpy as np

# Three cross-split pairs found by our near-duplicate script
pairs = [
    (
        Path(r"C:\D\train\images\car-wbs-GJ05JH2501_00000_jpg.rf.8849a5b00037ef295c904f2b0322a034.jpg"),
        Path(r"C:\D\valid\images\3f677265-d5fa-439f-be23-feaacce22c49___3e7fd381-0ae5-4421-8a70-279ee0ec1c61_848126147_2_1080x720_nissan-terrano-xl-d-plus-2014-diesel-upload-photos_jpg.rf.58959ee899e1f1bae03bdee29ccda672.jpg")
    ),
    (
        Path(r"C:\D\train\images\car-wbs-KA01CA2555_00000_png.rf.a77df5e5fa2d2b03f8020f7a5c8dc72e.jpg"),
        Path(r"C:\D\valid\images\car-wbs-KL01CA2555_00000_jpeg.rf.3e5ecd6cdfc9865de859e9527d3a1672.jpg")
    ),
    (
        Path(r"C:\D\valid\images\56b46df3-223c-42c8-a6bf-e95e5bac29cc___9214a754343030395508e104d7948167_large-jpg_jpeg.rf.dd61a13ae9236949869eead3eb97ff91.jpg"),
        Path(r"C:\D\test\images\fbc107b7-13d8-4a2d-b8be-7c96bd7d609c___new_9214a754343030395508e104d7948167_large-jpg_jpeg.rf.d05f83a78cae3a9201aa2559c59311a2.jpg")
    )
]

def prepare_image(image_path):
    image = cv2.imread(str(image_path))

    if image is None:
        print("Could not load:", image_path)
        return None

    # Resize for side-by-side comparison
    height, width = image.shape[:2]
    scale = min(500 / width, 350 / height)

    new_width = int(width * scale)
    new_height = int(height * scale)

    return cv2.resize(image, (new_width, new_height))


for index, (path1, path2) in enumerate(pairs, start=1):

    print(f"\nComparing pair {index}")
    print("Image 1:", path1.name)
    print("Image 2:", path2.name)

    image1 = prepare_image(path1)
    image2 = prepare_image(path2)

    if image1 is None or image2 is None:
        continue

    # Create a common-height display
    max_height = max(image1.shape[0], image2.shape[0])

    canvas1 = np.zeros((max_height, image1.shape[1], 3), dtype=np.uint8)
    canvas2 = np.zeros((max_height, image2.shape[1], 3), dtype=np.uint8)

    canvas1[:image1.shape[0], :] = image1
    canvas2[:image2.shape[0], :] = image2

    combined = np.hstack((canvas1, canvas2))

    cv2.imshow(f"Near Duplicate Pair {index}", combined)

    print("Press any key to view the next pair.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("\nVisual comparison completed!")
