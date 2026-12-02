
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

## 2. Original Dataset Statistics

The original downloaded dataset contained:

| Split | Images |
|---|---:|
| Train | 2,069 |
| Validation | 336 |
| Test | 169 |
| **Total** | **2,574** |

## 3. Final Prepared Dataset Statistics

After annotation conversion, validation, duplicate review, and cleanup:

| Split | Images | Label Files | Bounding Boxes |
|---|---:|---:|---:|
| Train | 2,068 | 2,068 | 2,083 |
| Validation | 333 | 333 | 337 |
| Test | 169 | 169 | 171 |
| **Total** | **2,570** | **2,570** | **2,591** |

### Dataset Quality Checks

- All 2,570 images have matching label files.
- All images were verified as readable.
- No corrupted images were found.
- All images have a resolution of 640 × 640 pixels.
- No empty label files remain.
- No invalid bounding-box coordinates remain.
- No exact duplicate images were found.
- Three confirmed cross-split duplicates and one confirmed within-training duplicate were removed from the active dataset.
- Six additional near-duplicate pairs were identified within the training split and retained pending further visual review.

## 4. Annotation Format

The dataset uses YOLO object detection format.

Each annotation contains:

`class_id x_center y_center width height`

Coordinates are normalized between 0 and 1.

Polygon annotations from the original dataset were converted into enclosing rectangular bounding boxes.

The dataset contains one object class:

- Class ID: 0
- Class Name: IndianNumberPlate

## 5. Dataset Preparation

- Downloaded the dataset in YOLO format.
- Preserved the original downloaded dataset.
- Converted polygon annotations into rectangular bounding boxes.
- Created a separate prepared dataset at `C:\D`.
- Verified image-label matching and annotation structure.
- Checked image readability, resolution, annotation coordinates, and class distribution.
- Performed exact and near-duplicate image checks.
- Reviewed bounding-box quality and annotation distribution.
- Created supporting validation and visualization scripts.

## 6. Model Training and Evaluation

A pretrained YOLO11n model was fine-tuned using the prepared dataset in Google Colab with a Tesla T4 GPU.

### Training Configuration

- Model: YOLO11n
- Epochs: 10
- Image size: 640 × 640
- Batch size: 16
- Device: Google Colab Tesla T4 GPU
- Pretrained weights: YOLO11n

### Validation Results

| Metric | Result |
|---|---:|
| Precision | 98.3% |
| Recall | 97.9% |
| mAP@50 | 97.7% |
| mAP@50-95 | 75.6% |

### Test Results

| Metric | Result |
|---|---:|
| Precision | 98.83% |
| Recall | 99.15% |
| mAP@50 | 98.89% |
| mAP@50-95 | 77.57% |

The test evaluation used 169 images containing 171 annotated number plates.

These results represent performance on the held-out test split from the same dataset source. They do not guarantee performance on unseen real-world CCTV footage.

## 7. Real-World Testing

The trained model was also tested on three separately captured vehicle images.

The best observed setting among the tested configurations was:

- Image size: 960
- Confidence threshold: 0.40

Observed detections:

| Image | Detected Plates |
|---|---:|
| vehicle_10.png | 1 |
| vehicle_15.png | 1 |
| vehicle_5.png | 3 |
| **Total** | **5** |

These are preliminary results from a small real-world sample, not a comprehensive performance evaluation.

## 8. Known Limitations and Future Work

- Only three separate real-world images have been tested so far.
- Small, distant, blurred, or poorly illuminated number plates may be missed.
- Additional real-world data is required to evaluate generalization.
- OCR-based number plate text recognition is not yet implemented.
- Vehicle tracking and backend integration are planned for later stages.

## 9. Intended Use

This prepared dataset is intended for training and evaluating a YOLO-based Indian vehicle number plate detection model.

Optical Character Recognition (OCR), vehicle tracking, and backend integration will be handled in later project stages.

## 10. License and Attribution

The source dataset is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).

Source: https://universe.roboflow.com/quobotic/indian-number-plate

Dataset modifications include annotation format conversion, duplicate removal, and dataset quality checks.
