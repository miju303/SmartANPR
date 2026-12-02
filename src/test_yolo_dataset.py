
from pathlib import Path
from ultralytics.data.utils import check_det_dataset

# Dataset configuration file
yaml_path = r"C:\D\data.yaml"

# Check whether the dataset is accessible
dataset = check_det_dataset(yaml_path)

print("\n========== YOLO DATASET TEST ==========")

print("Dataset loaded successfully!")
print("Number of classes:", dataset["nc"])
print("Class names:", dataset["names"])
print("Training images:", dataset["train"])
print("Validation images:", dataset["val"])
print("Test images:", dataset["test"])

