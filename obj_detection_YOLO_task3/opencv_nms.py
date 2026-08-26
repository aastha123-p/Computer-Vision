import numpy as np
import cv2


# -----------------------------
# Our IoU function
# -----------------------------

def calculate_iou(box1, box2):

    x1 = max(box1[0], box2[0])
    y1 = max(box1[1], box2[1])

    x2 = min(box1[2], box2[2])
    y2 = min(box1[3], box2[3])

    width = max(0, x2 - x1)
    height = max(0, y2 - y1)

    intersection = width * height

    area1 = (
        (box1[2] - box1[0]) *
        (box1[3] - box1[1])
    )

    area2 = (
        (box2[2] - box2[0]) *
        (box2[3] - box2[1])
    )

    union = area1 + area2 - intersection

    return intersection / union


# -----------------------------
# Our NMS function
# -----------------------------

def nms(boxes, scores, iou_threshold=0.5):

    order = scores.argsort()[::-1]

    keep = []

    while len(order) > 0:

        current = order[0]

        keep.append(current)

        remaining = []

        for index in order[1:]:

            iou = calculate_iou(
                boxes[current],
                boxes[index]
            )

            if iou < iou_threshold:
                remaining.append(index)

        order = np.array(remaining)

    return keep


# -----------------------------
# Test boxes
# -----------------------------

boxes = np.array([
    [100, 100, 300, 300],
    [120, 120, 310, 310],
    [400, 400, 500, 500]
])

scores = np.array([
    0.95,
    0.85,
    0.80
])


# -----------------------------
# Our NMS
# -----------------------------

our_result = nms(
    boxes,
    scores,
    iou_threshold=0.5
)

print("Our NMS:", our_result)


# -----------------------------
# Convert XYXY → XYWH
# for OpenCV
# -----------------------------

opencv_boxes = []

for box in boxes:

    x1, y1, x2, y2 = box

    width = x2 - x1
    height = y2 - y1

    opencv_boxes.append([
        x1,
        y1,
        width,
        height
    ])


# -----------------------------
# OpenCV NMS
# -----------------------------

opencv_result = cv2.dnn.NMSBoxes(
    opencv_boxes,
    scores.tolist(),
    score_threshold=0.5,
    nms_threshold=0.5
)

print("OpenCV NMS:", opencv_result)