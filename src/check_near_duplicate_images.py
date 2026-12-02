
from pathlib import Path
import cv2

# Converted dataset location
DATASET_PATH = Path(r"C:\D")

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp"}

# Lower threshold = stricter similarity check
SIMILARITY_THRESHOLD = 5

splits = ["train", "valid", "test"]

image_hashes = []

def calculate_difference_hash(image_path):
    """Generate a visual hash using image differences."""

    image = cv2.imread(str(image_path))

    if image is None:
        print("Could not read:", image_path)
        return None

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Resize to 9x8 pixels
    resized = cv2.resize(gray, (9, 8))

    # Compare neighbouring pixel intensities
    difference = resized[:, 1:] > resized[:, :-1]

    # Convert the 64 comparisons into one integer
    hash_value = 0

    for bit in difference.flatten():
        hash_value = (hash_value << 1) | int(bit)

    return hash_value


# Generate hashes for every image
for split in splits:

    image_folder = DATASET_PATH / split / "images"

    print(f"\nProcessing {split.upper()} images...")

    for image_path in image_folder.iterdir():

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        image_hash = calculate_difference_hash(image_path)

        if image_hash is not None:
            image_hashes.append((image_path, split, image_hash))


print("\nComparing images...")

similar_pairs = []
cross_split_pairs = []

# Compare every pair of images
for i in range(len(image_hashes)):

    path1, split1, hash1 = image_hashes[i]

    for j in range(i + 1, len(image_hashes)):

        path2, split2, hash2 = image_hashes[j]

        # Count different bits between hashes
        distance = (hash1 ^ hash2).bit_count()

        if distance <= SIMILARITY_THRESHOLD:

            similar_pairs.append((path1, path2, distance))

            if split1 != split2:
                cross_split_pairs.append(
                    (path1, split1, path2, split2, distance)
                )


# Display results
print("\n========== NEAR-DUPLICATE SUMMARY ==========")

print("Images processed:", len(image_hashes))
print("Similar image pairs found:", len(similar_pairs))
print("Similar pairs across different splits:", len(cross_split_pairs))

print("\n========== SIMILAR IMAGE PAIRS ==========")

for path1, path2, distance in similar_pairs[:100]:

    print("\nImage 1:", path1)
    print("Image 2:", path2)
    print("Difference score:", distance)

if len(similar_pairs) > 100:
    print("\nOnly first 100 pairs displayed.")

print("\nInspection completed!")
