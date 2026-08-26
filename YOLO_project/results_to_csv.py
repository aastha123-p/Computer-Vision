from ultralytics import YOLO
import csv

# Load YOLO model
model = YOLO("yolov8n.pt")
# Run detection 
results = model.predict(
    source = "test_images",
    conf = 0.25
)

# Create CSV
with open("predictions.csv","w", newline="") as file:
    writer = csv.writer(file)

    #csv header

    writer.writerow([
        "Image_name",
        "class",
        "confidence",
        "x1"
        "y1"
        "x2"
        "y2"
    ])

    #process each image 
    for result in results:
        image_name = result.path.split("\\")[-1]
        boxes = result.boxes
        # Process each detected object
        for box in boxes:

            # Bounding box
            x1, y1, x2, y2 = box.xyxy[0].tolist()

            # Confidence
            confidence = float(box.conf[0])

            # Class ID
            class_id = int(box.cls[0])

            # Class name
            class_name = result.names[class_id]

            # Write row
            writer.writerow([
                image_name,
                class_name,
                confidence,
                x1,
                y1,
                x2,
                y2
            ])

print("CSV created successfully!")