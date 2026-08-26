from ultralytics import YOLO

# Load pretrained YOLOv8 Nano
model = YOLO("yolov8n.pt")

# Train
results = model.train(
    data="data.yaml",
    epochs=50,
    imgsz=640,
    batch=4,
    patience=10,
    optimizer="auto",
    pretrained=True,
    project="runs",
    name="construction_yolov8n"
)

