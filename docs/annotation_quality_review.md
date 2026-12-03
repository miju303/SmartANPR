
# SmartANPR â€” Annotation Quality Review

## 1. Purpose

To evaluate whether the Indian number plate bounding-box annotations are correctly structured, positioned, and suitable for YOLO object detection training.

## 2. Final Structural Verification

The prepared dataset was checked after annotation conversion, correction, and duplicate cleanup.

| Check | Final Result |
|---|---:|
| Total images | 2,570 |
| Total label files | 2,570 |
| Total bounding-box annotations | 2,591 |
| Polygon annotations remaining | 0 |
| Invalid annotations | 0 |
| Empty label files | 0 |
| Missing label files | 0 |
| Extra label files | 0 |
| Corrupted images | 0 |

All images have matching YOLO label files.

## 3. Annotation Conversion and Correction

- Converted polygon annotations into enclosing rectangular bounding boxes.
- Preserved existing standard YOLO bounding-box annotations.
- Identified one validation image with an empty label file.
- Reviewed the image and corrected its annotation using CVAT.
- Verified the corrected YOLO annotation.
- Rechecked the dataset to confirm that no empty label files remained.

## 4. Visual Inspection

- Inspected selected training, validation, and test annotations.
- Used visualization scripts to inspect ground-truth bounding boxes.
- Checked whether bounding boxes covered the visible number plate regions.
- Reviewed bounding-box size distribution and annotations per image.
- Identified cases where bounding boxes were too small or incorrectly positioned during visual review.

Visual inspection was performed on selected samples, not every image in the dataset.

## 5. Duplicate Image Review

- Exact duplicate image check: No exact duplicates found.
- Near-duplicate image check: Six similar pairs remained within the training split.
- Three confirmed cross-split duplicate pairs were removed from the active dataset.
- One confirmed duplicate pair within the training split was reviewed and one copy was removed.
- Remaining six near-duplicate pairs were retained pending further visual review.

Removed files and review backups were kept separately from the active dataset.

## 6. Bounding-Box and Dataset Checks

The following validation checks were performed:

- Image and label file matching.
- Image readability and resolution verification.
- YOLO annotation coordinate validation.
- Class distribution verification.
- Bounding-box size distribution analysis.
- Number of annotations per image.
- Exact duplicate image detection.
- Near-duplicate image detection.
- Ground-truth bounding-box visualization.

All active annotations passed the final structural validation checks.

## 7. Final Dataset Summary

| Split | Images | Bounding Boxes |
|---|---:|---:|
| Train | 2,068 | 2,083 |
| Validation | 333 | 337 |
| Test | 169 | 171 |
| **Total** | **2,570** | **2,591** |

## 8. Current Status

The dataset preparation and structural annotation validation stages are complete.

The prepared dataset is ready for YOLO11n model training and evaluation.

Some additional near-duplicate pairs remain under review. Visual annotation quality has been checked through selected samples; exhaustive manual inspection of every annotation has not been completed.


### Additional finding - Empty source annotation

- Split: Validation
- Image: BR9_jpg.rf.e9b3fd453fb6f72c905ac4d6160cda22.jpg
- Original annotation: Empty label file.
- Visual inspection: A vehicle number plate is visible.
- Prepared dataset: Contains one YOLO bounding-box annotation.
- Prepared annotation: Visually appears consistent with the number plate.
- Action: Preserved the original source files and retained the prepared annotation.

This finding demonstrates why visual annotation inspection is necessary in addition to automated validation.


