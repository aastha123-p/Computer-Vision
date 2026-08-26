from ultralytics import YOLO
import os
import csv
# Load your trained model
model = YOLO(
    r"C:\Users\Desktop\Computer-Vision\runs\detect\runs\construction_yolov8n-5\weights\best.pt"
)

# Your test/validation images
image_folder = r"C:\Users\Desktop\Computer-Vision\Site_Detection_Pro\Construction_site_yolov8\dataset\images\val"

# Run predictions
results = model.predict(
    source=image_folder,
    save=True,
    save_conf=True,
    conf=0.25
)

print("\nPrediction completed!")
print("Check the prediction images in the 'runs/detect/predict' folder.")


# Create CSV
csv_file = "error_analysis.csv"

with open(csv_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Image",
        "Problem",
        "Root Cause",
        "Notes"
    ])

    print("\nEnter the details for your 10 worst predictions.\n")

    for i in range(10):

        image_name = input(f"{i+1}. Image name: ")

        problem = input(
            "Problem (False Positive / False Negative / Wrong Class): "
        )

        reason = input(
            "Root cause (Small object / Occlusion / Wrong label / Class confusion): "
        )

        notes = input("Short explanation: ")

        writer.writerow([
            image_name,
            problem,
            reason,
            notes
        ])

print("\nDone!")
print(f"Report saved as: {csv_file}")