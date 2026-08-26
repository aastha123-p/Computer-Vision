import cv2
video_capture = cv2.VideoCapture("161933-824623538_medium.mp4")
while True:
    ret, frame = video_capture.read()
    if not ret:
        break
    cv2.imshow("Video Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Video playback stopped by user.")
        break
    frame_width = int(video_capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    codec = cv2.VideoWriter_fourcc(*'XVID')
    output_video = cv2.VideoWriter('output_video.avi', codec, 20.0, (frame_width, frame_height))
    output_video.write(frame)
    cv2.imshow("Video Frame", frame)
output_video.release()
video_capture.release()
cv2.destroyAllWindows()