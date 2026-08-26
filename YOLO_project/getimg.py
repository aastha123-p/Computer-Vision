import kagglehub
import os
import glob
import shutil
import random

# Download/cache Kaggle dataset
path = kagglehub.dataset_download("ishan230704/images-20")

print("Dataset downloaded to:")
print(path)

# Find all images inside the dataset
images = []

for extension in ["*.jpg", "*.jpeg", "*.png", "*.JPG", "*.JPEG", "*.PNG"]:
    images.extend(
        glob.glob(
            os.path.join(path, "**", extension),
            recursive=True
        )
    )

print("Total images found:", len(images))

# Select exactly 20 random images
images_20 = random.sample(images, 20)

# Create folder inside your current VS Code project
output_folder = "test_images"
os.makedirs(output_folder, exist_ok=True)

# Copy selected images
for i, image in enumerate(images_20, start=1):

    extension = os.path.splitext(image)[1]

    destination = os.path.join(
        output_folder,
        f"image_{i}{extension}"
    )

    shutil.copy2(image, destination)

print("\n20 images copied successfully!")
print("Location:", os.path.abspath(output_folder))