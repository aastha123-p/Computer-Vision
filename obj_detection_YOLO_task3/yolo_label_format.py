def xyxy_to_yolo(box,image_width,image_height,class_id):
    x1, y1, x2, y2 = box
    width = x2 - x1
    height = y2 - y1
    x_center = (x1 + x2) / 2
    y_center = (y1 + y2) / 2
    x_center_norm = x_center / image_width
    y_center_norm = y_center / image_height
    width_norm = width / image_width
    height_norm = height / image_height
    return (x_center_norm, y_center_norm, width_norm, height_norm)


image_widht = 640
image_height = 480
boxes= [[100,50,300,250], [350,100,500,300], [200,200,400,400]]      
'''for box in boxes:
    x1, y1, x2, y2 = box
    width = x2 - x1
    height = y2 - y1
    print(f"Box coordinates: ({x1}, {y1}), ({x2}, {y2})")
    print(f"Width: {width}, Height: {height}")
    x_center = (x1 + x2) / 2
    y_center = (y1 + y2) / 2
    x_center_norm = x_center / image_widht
    y_center_norm = y_center / image_height
    width_norm = width / image_widht
    height_norm = height / image_height
    print(f"Normalized coordinates: ({x_center_norm:.4f}, {y_center_norm:.4f}), Width: {width_norm:.4f}, Height: {height_norm:.4f}")'''
#convert the boxes to YOLO format
yolo_boxes = xyxy_to_yolo(boxes[0], image_widht, image_height,class_id=0)

print("YOLO format boxes:", yolo_boxes)