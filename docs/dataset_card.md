# SmartANPR — Dataset Card

## 1. Dataset Information

- **Project:** Real-Time Indian Vehicle Number Plate Detection and Recognition System
- **Dataset Name:** Indian Number Plate Computer Vision Dataset
- **Creator:** Quobotic
- **Source:** https://universe.roboflow.com/quobotic/indian-number-plate
- **Dataset Version:** v3
- **License:** CC BY 4.0
- **Task:** Object Detection
- **Class:** IndianNumberPlate

## 2. Dataset Statistics

| Split | Images |
|---|---:|
| Train | 2,069 |
| Validation | 336 |
| Test | 169 |
| **Total** | **2,574** |

- Total label files: 2,574
- Total bounding-box annotations: 2,594
- Polygon annotations converted to bounding boxes: 275
- Empty label files: 1 (pending review)
- Invalid annotations detected: 0

## 3. Annotation Format

The dataset uses YOLO object detection format.

Each annotation contains:

`class_id x_center y_center width height`

Coordinates are normalized between 0 and 1.

## 4. Dataset Preparation

- Downloaded the dataset in YOLOv8 format.
- Preserved the original downloaded dataset.
- Converted polygon annotations into rectangular bounding boxes.
- Created a separate converted dataset at `C:\D`.
- Verified image-label matching and annotation structure.
- Performed initial visual inspection of training images.

## 5. Known Issues

One validation image has an empty label file. The number plate appears slightly blurry but visible. Its annotation is pending manual correction and verification in CVAT.

## 6. Intended Use

This dataset is prepared for training and evaluating a YOLO-based Indian vehicle number plate detection model.

OCR recognition will be handled in a later project stage.