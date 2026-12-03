from pathlib import Path
import math

ROOT = Path(r"C:\D")
TOLERANCE = 1e-6

for split in ["train", "valid", "test"]:
    label_files = list((ROOT / split / "labels").glob("*.txt"))

    rows = 0
    empty = 0
    malformed = 0
    invalid_class = 0
    invalid_coordinates = 0

    for file in label_files:
        lines = file.read_text().splitlines()

        if not any(line.strip() for line in lines):
            empty += 1

        for line in lines:
            if not line.strip():
                continue

            rows += 1
            parts = line.split()

            try:
                values = [float(value) for value in parts]
            except ValueError:
                malformed += 1
                continue

            if len(values) != 5:
                malformed += 1
                continue

            if not math.isfinite(values[0]) or values[0] != 0:
                invalid_class += 1

            coordinates = values[1:]

            if (
                not all(math.isfinite(value) for value in coordinates)
                or any(
                    value < -TOLERANCE or value > 1 + TOLERANCE
                    for value in coordinates
                )
            ):
                invalid_coordinates += 1

    print(f"\n{split.upper()} VALIDATION")
    print("Label files:", len(label_files))
    print("Annotation rows:", rows)
    print("Empty files:", empty)
    print("Malformed rows:", malformed)
    print("Invalid classes:", invalid_class)
    print("Invalid coordinates:", invalid_coordinates)