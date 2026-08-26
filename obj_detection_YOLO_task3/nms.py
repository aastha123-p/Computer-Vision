#implement nms 
#create some boxes and scores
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

boxes = np.array([[100, 50, 300, 250], [150, 100, 350, 300], [200, 150, 400, 350], [250, 200, 450, 400]])
scores = np.array([0.9, 0.8, 0.7, 0.6])
def nms(boxes, scores, iou_threshold):
    
    # Sort the boxes by scores in descending order
    sorted_indices = np.argsort(scores)[::-1]
    selected_indices = []

    while len(sorted_indices) > 0:
        # Select the box with the highest score
        current_index = sorted_indices[0]
        selected_indices.append(current_index)

        # Calculate IoU of the selected box with the rest
        ious = np.array([calculate_iou(boxes[current_index], boxes[i]) for i in sorted_indices[1:]])

        # Keep boxes with IoU less than the threshold
        if iou_threshold is not None:
            sorted_indices = sorted_indices[1:][ious < iou_threshold]
        
    return selected_indices

selected_indices = nms(boxes, scores, iou_threshold=0.5)
print("Selected indices after NMS:", selected_indices)  


