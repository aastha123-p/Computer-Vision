import os
from collections import Counter

# CHANGE THIS to the folder that contains images and labels
dataset_path = r"train"

labels_path = os.path.join(dataset_path, "labels")

print("Dataset path:", dataset_path)
print("Labels path:", labels_path)

# Check if labels folder exists
if not os.path.exists(labels_path):
    print("❌ Labels folder NOT found!")
    print("Check your dataset path.")
    exit()

# Get all files
files = os.listdir(labels_path)

print("Total files in labels folder:", len(files))

# Find txt files
label_files = [
    file for file in files
    if file.lower().endswith(".txt")
]

print("TXT label files:", len(label_files))

# Count classes
class_counts = Counter()

for file in label_files:

    file_path = os.path.join(labels_path, file)

    with open(file_path, "r") as f:

        for line in f:

            line = line.strip()

            if not line:
                continue

            parts = line.split()

            print("Reading:", file, "→", parts)

            if len(parts) >= 5:

                class_id = int(parts[0])

                class_counts[class_id] += 1


print("\n==============================")
print("OBJECTS PER CLASS")
print("==============================")

if len(class_counts) == 0:

    print("❌ No YOLO annotations were found.")

else:

    for class_id, count in sorted(class_counts.items()):

        print(
            f"Class {class_id}: {count} objects"
        )