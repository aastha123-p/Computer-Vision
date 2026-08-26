from ultralytics import YOLO
#Load YOLO model
model = YOLO("yolo11n.pt")
#Three confidence thresholds
confidences = [0.25,0.50,0.75]
for conf in confidences :
    results = model.predict(
        source = "test_images",
        conf = conf ,
        save = True
    )
    total_detections = sum(
        len(result.boxes)
        for result in results
    )
    print (
        f"Confidence = {conf} "
        f"-> Total detection ={total_detections} "
    )