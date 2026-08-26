from ultralytics import YOLO
import os
import cv2
import shutil

# ============================================================
# 1. LOAD MODEL
# ============================================================

model = YOLO(
    r"C:\Users\Desktop\Computer-Vision\runs\detect\runs\construction_yolov8n-5\weights\best.pt"
)

# ============================================================
# 2. PATHS
# ============================================================

image_folder = r"C:\Users\Desktop\Computer-Vision\Site_Detection_Pro\Construction_site_yolov8\dataset\images\val"

label_folder = r"C:\Users\Desktop\Computer-Vision\Site_Detection_Pro\Construction_site_yolov8\dataset\labels\val"

# Folder where 10 worst images will be stored
output_folder = os.path.join(
    os.path.dirname(image_folder),
    "error_analysis"
)

# Create folder
os.makedirs(output_folder, exist_ok=True)

# ============================================================
# 3. GET IMAGES
# ============================================================

image_files = [
    f for f in os.listdir(image_folder)
    if f.lower().endswith((".jpg", ".jpeg", ".png"))
]

bad_predictions = []

# ============================================================
# 4. PROCESS IMAGES
# ============================================================

for image_name in image_files:

    image_path = os.path.join(image_folder, image_name)

    label_name = os.path.splitext(image_name)[0] + ".txt"
    label_path = os.path.join(label_folder, label_name)

    image = cv2.imread(image_path)

    if image is None:
        continue

    height, width = image.shape[:2]

    # --------------------------------------------------------
    # Ground truth
    # --------------------------------------------------------

    ground_truth = []

    if os.path.exists(label_path):

        with open(label_path, "r") as f:

            for line in f:

                values = line.strip().split()

                if len(values) < 5:
                    continue

                class_id = int(values[0])

                x_center = float(values[1]) * width
                y_center = float(values[2]) * height
                box_width = float(values[3]) * width
                box_height = float(values[4]) * height

                x1 = x_center - box_width / 2
                y1 = y_center - box_height / 2
                x2 = x_center + box_width / 2
                y2 = y_center + box_height / 2

                ground_truth.append(
                    (class_id, x1, y1, x2, y2)
                )

    # --------------------------------------------------------
    # Predictions
    # --------------------------------------------------------

    results = model.predict(
        source=image_path,
        conf=0.25,
        verbose=False
    )

    result = results[0]

    predictions = []

    if result.boxes is not None:

        for box in result.boxes:

            cls = int(box.cls[0])
            conf = float(box.conf[0])

            x1, y1, x2, y2 = box.xyxy[0].tolist()

            predictions.append(
                (cls, conf, x1, y1, x2, y2)
            )

    # ========================================================
    # FIND ERROR
    # ========================================================

    error = False
    cause = "Unknown"

    # --------------------------------------------------------
    # SMALL OBJECT / OCCLUSION
    # --------------------------------------------------------

    if len(ground_truth) > len(predictions):

        error = True

        small_object = False

        for gt in ground_truth:

            _, x1, y1, x2, y2 = gt

            box_area = (x2 - x1) * (y2 - y1)
            image_area = width * height

            object_ratio = box_area / image_area

            if object_ratio < 0.02:

                small_object = True
                break

        if small_object:
            cause = "Small object"
        else:
            cause = "Occlusion"

    # --------------------------------------------------------
    # CLASS CONFUSION
    # --------------------------------------------------------

    elif len(ground_truth) > 0 and len(predictions) > 0:

        for gt in ground_truth:

            gt_class = gt[0]

            for pred in predictions:

                pred_class = pred[0]

                if gt_class != pred_class:

                    error = True
                    cause = "Class confusion"
                    break

            if error:
                break

    # --------------------------------------------------------
    # POSSIBLE BAD LABEL
    # --------------------------------------------------------

    elif len(predictions) > len(ground_truth):

        error = True
        cause = "Bad label"

    # --------------------------------------------------------
    # STORE ERROR
    # --------------------------------------------------------

    if error:

        error_score = abs(
            len(ground_truth) - len(predictions)
        )

        for pred in predictions:

            confidence = pred[1]

            if confidence < 0.40:
                error_score += 1

        bad_predictions.append({
            "image": image_name,
            "cause": cause,
            "score": error_score
        })


# ============================================================
# 5. SORT AND GET TOP 10
# ============================================================

bad_predictions = sorted(
    bad_predictions,
    key=lambda x: x["score"],
    reverse=True
)

worst_10 = bad_predictions[:10]


# ============================================================
# 6. COPY 10 IMAGES INTO FOLDER
# ============================================================

print("\n======================================")
print("10 WORST PREDICTIONS")
print("======================================\n")

for i, item in enumerate(worst_10, start=1):

    source = os.path.join(
        image_folder,
        item["image"]
    )

    # Add number to filename
    new_name = f"{i:02d}_{item['cause']}_{item['image']}"

    destination = os.path.join(
        output_folder,
        new_name
    )

    shutil.copy2(source, destination)

    print(
        f"{i}. {item['image']} -> {item['cause']}"
    )


print("\n======================================")
print("DONE!")
print("======================================")

print("\n10 images saved in:")
print(output_folder)