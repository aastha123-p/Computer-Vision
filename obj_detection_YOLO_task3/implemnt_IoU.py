import numpy as np
def calculate_iou(box1, box2):

#find the intersection over union of two boxes
    x1 = max(box1[0], box2[0])
    y1 = max(box1[1], box2[1])
    x2 = min(box1[2], box2[2])
    y2 = min(box1[3], box2[3])
# Calculate the area of the intersection
    intersection_area = max(0, x2 - x1) * max(0, y2 - y1)
# Calculate the area of both boxes
    box1_area = (box1[2] - box1[0]) * (box1[3] - box1[1])
    box2_area = (box2[2] - box2[0]) * (box2[3] - box2[1])
# Calculate the union area

    union_area = box1_area + box2_area - intersection_area
# Calculate the IoU
    iou = intersection_area / union_area if union_area != 0 else 0
    print(f"Box1: {box1}, Box2: {box2}, IoU: {iou:.4f}")

box1 = [100, 50, 300, 250]
box2 = [150, 100, 350, 300]
iou = calculate_iou(box1, box2)




