from ultralytics import YOLO
import cv2
import time

#open video capture
cap = cv2.VideoCapture("15067301_2560_1440_30fps.mp4")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("Video has ended or failed, try a different video format!")
        break

    # Load the YOLO model
    model = YOLO("YOLO_project\yolov8n.pt")

    # Perform object detection on the frame
    results = model(frame)

    # Render the results on the frame
    annotated_frame = results[0].plot()

    # Display the annotated frame
    cv2.imshow("YOLO Object Detection", annotated_frame)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()


