from pathlib import Path

import pandas as pd
from ultralytics import YOLO


# -----------------------------
# Configuration
# -----------------------------

IMAGE_DIR = Path("data/raw/images")
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_CSV = OUTPUT_DIR / "yolo_detections.csv"


# -----------------------------
# Load YOLO model
# -----------------------------

print("Loading YOLOv8 model...")

model = YOLO("yolov8n.pt")

print("Model loaded successfully.\n")


# -----------------------------
# Find all images
# -----------------------------

image_files = list(IMAGE_DIR.rglob("*.jpg"))

print(f"Found {len(image_files)} images.\n")


results_data = []


# -----------------------------
# Process images
# -----------------------------

for image_path in image_files:

    print(f"Processing: {image_path}")

    results = model(image_path)

    message_id = image_path.stem
    channel_name = image_path.parent.name

    detected_objects = []

    max_confidence = 0.0

    for result in results:

        for box in result.boxes:

            class_id = int(box.cls[0])

            class_name = model.names[class_id]

            confidence = float(box.conf[0])

            detected_objects.append(class_name)

            if confidence > max_confidence:
                max_confidence = confidence

    # Remove duplicates
    detected_objects = list(set(detected_objects))

    # -----------------------------
    # Image Classification
    # -----------------------------

    has_person = "person" in detected_objects

    has_product = any(
        obj in detected_objects
        for obj in [
            "bottle",
            "cup",
            "wine glass",
            "bowl",
            "vase",
        ]
    )

    if has_person and has_product:
        image_category = "promotional"

    elif has_product:
        image_category = "product_display"

    elif has_person:
        image_category = "lifestyle"

    else:
        image_category = "other"

    results_data.append({

        "message_id": int(message_id),

        "channel_name": channel_name,

        "detected_class": ", ".join(detected_objects),

        "confidence_score": round(max_confidence, 3),

        "image_category": image_category,

        "image_path": str(image_path)

    })


# -----------------------------
# Save CSV
# -----------------------------

df = pd.DataFrame(results_data)

df.to_csv(OUTPUT_CSV, index=False)

print("\n-----------------------------------")
print("Detection completed successfully!")
print(f"Images processed : {len(df)}")
print(f"Results saved to : {OUTPUT_CSV}")
print("-----------------------------------")