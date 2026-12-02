
from ultralytics import YOLO
from pathlib import Path

# Load a pretrained YOLO model
model = YOLO("yolo11n.pt")

# Dataset location
dataset_path = Path(r"C:\D\train\images")

# Select one training image
image_path = next(dataset_path.glob("*.jpg"))

# Run prediction on the selected image
results = model.predict(
    source=str(image_path),
    conf=0.25,
    save=True
)

print("Image:", image_path.name)
print("Number of detected objects:", len(results[0].boxes))
print("Visualization saved successfully!")
