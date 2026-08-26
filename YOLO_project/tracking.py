'''from ultralytics import YOLO
import cv2
model = YOLO("yolo11n.pt")
video_path = "15067301_2560_1440_30fps.mp4"
results = model.track(source=video_path, show=True, stream=True, tracker="bytetrack.yaml", conf=0.5, persist=True)
for result in results:
    frame = result.plot()
    cv2.imshow("YOLO Object Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()'''

from ultralytics import YOLO
import cv2
model = YOLO("yolo11n.pt")
video_path = "15067301_2560_1440_30fps.mp4"
#open video capture
cap = cv2.VideoCapture(video_path)
#line position
line_position = 700
#IDs that already crossed the line
crossed_ids = set()
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("Video has ended or failed, try a different video format!")
        break
    #track the objects in the frame
    results = model.track(frame,persist=True,
                          tracker="bytetrack.yaml",
                          classes=[0] , # Track only the 'person' class
    verbose=True,)

    results = results[0]
    #draw detections
    frame = results.plot()
    #make sure tracking IDS EXIST
    if results.boxes.id is not None:
        BOXES = results.boxes.xyxy.cpu().numpy()
        IDS = results.boxes.id.cpu().numpy()
        for box, id in zip(BOXES, IDS):
            x1, y1, x2, y2 = map(int, box)
            #check if the object has crossed the line
            if y2 > line_position and id not in crossed_ids:
                crossed_ids.add(id)
                print(f"Object with ID {id} has crossed the line.")

    #draw the line
    cv2.line(frame, (0, line_position), (frame.shape[1], line_position), (0, 255, 0), 2)
    #display count of crossed objects
    cv2.putText(frame, f"Count: {len(crossed_ids)}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    #display the frame
    cv2.imshow("YOLO Object Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
                      
