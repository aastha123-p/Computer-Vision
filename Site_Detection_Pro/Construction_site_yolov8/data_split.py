import os
import random
import shutil

# ==========================================
# SETTINGS
# ==========================================

SOURCE_IMAGES = r"train\images"
SOURCE_LABELS = r"train\labels"

OUTPUT_DATASET = r"dataset"

TRAIN_RATIO = 0.70
VAL_RATIO = 0.20
TEST_RATIO = 0.10

RANDOM_SEED = 42


# ==========================================
# CHECK RATIOS
# ==========================================

if abs(TRAIN_RATIO + VAL_RATIO + TEST_RATIO - 1.0) > 1e-9:
    raise ValueError("Train/Val/Test ratios must add up to 1")

# ==========================================
# CREATE FOLDERS
# ==========================================

for split in ["train", "val", "test"]:

    os.makedirs(
        os.path.join(
            OUTPUT_DATASET,
            "images",
            split
        ),
        exist_ok=True
    )

    os.makedirs(
        os.path.join(
            OUTPUT_DATASET,
            "labels",
            split
        ),
        exist_ok=True
    )


# ==========================================
# GET IMAGES
# ==========================================

image_extensions = (
    ".jpg",
    ".jpeg",
    ".png",
    ".bmp",
    ".webp"
)

images = [
    file
    for file in os.listdir(SOURCE_IMAGES)
    if file.lower().endswith(image_extensions)
]

print("Total images:", len(images))


# ==========================================
# SHUFFLE
# ==========================================

random.seed(RANDOM_SEED)

random.shuffle(images)


# ==========================================
# CALCULATE SPLIT
# ==========================================

total = len(images)

train_count = int(total * TRAIN_RATIO)
val_count = int(total * VAL_RATIO)

train_images = images[:train_count]

val_images = images[
    train_count:
    train_count + val_count
]

test_images = images[
    train_count + val_count:
]


print("\nSplit:")
print("Train:", len(train_images))
print("Val:", len(val_images))
print("Test:", len(test_images))


# ==========================================
# COPY FUNCTION
# ==========================================

def copy_dataset(images_list, split):

    for image_file in images_list:

        # Image path
        image_source = os.path.join(
            SOURCE_IMAGES,
            image_file
        )

        image_destination = os.path.join(
            OUTPUT_DATASET,
            "images",
            split,
            image_file
        )

        # Label filename
        image_name = os.path.splitext(image_file)[0]

        label_file = image_name + ".txt"

        label_source = os.path.join(
            SOURCE_LABELS,
            label_file
        )

        label_destination = os.path.join(
            OUTPUT_DATASET,
            "labels",
            split,
            label_file
        )

        # Check label exists
        if not os.path.exists(label_source):

            print(
                f"WARNING: Missing label for {image_file}"
            )

            continue

        # Copy image
        shutil.copy2(
            image_source,
            image_destination
        )

        # Copy label
        shutil.copy2(
            label_source,
            label_destination
        )


# ==========================================
# COPY DATA
# ==========================================

copy_dataset(
    train_images,
    "train"
)

copy_dataset(
    val_images,
    "val"
)

copy_dataset(
    test_images,
    "test"
)


print("\n✅ Dataset split completed!")