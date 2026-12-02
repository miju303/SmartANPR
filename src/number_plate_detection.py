
from ultralytics import YOLO

# Load the trained SmartANPR model
model = YOLO("models/best.pt")

# Input vehicle image
image_path = "data/real_world_test"

# Run number plate detection
results = model.predict(
    source=image_path,
    imgsz=960,
    conf=0.40,
    save=True,
    project="runs/detect",
    name="smartanpr_detection"
)

# Display detection results
for result in results:

    print("Detection completed!")

    print("Total number plates detected:", len(result.boxes))

    for box in result.boxes:
        confidence = float(box.conf[0])

        print("Class:", model.names[int(box.cls[0])])
        print("Confidence:", round(confidence, 2))

print("SmartANPR detection process finished!")