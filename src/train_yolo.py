
from ultralytics import YOLO

# Load the lightweight YOLO11 Nano model
model = YOLO("yolo11n.pt")

# Training configuration
results = model.train(
    data=r"C:\D\data.yaml",
    epochs=10,
    imgsz=416,
    batch=1,
    device="cpu",
    workers=0,
    cache=False,
    project="runs/detect",
    name="smartanpr_yolo11n"
)

print("Training completed!")
