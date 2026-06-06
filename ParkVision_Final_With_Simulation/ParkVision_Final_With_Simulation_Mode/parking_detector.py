import cv2
import json
import os
import random

# Try loading YOLO (for real camera mode)
REAL_MODE = False
model = None
try:
    print("Loading YOLO model...")
    from ultralytics import YOLO
    model = YOLO("yolov8n.pt", verbose=False)
    REAL_MODE = True
    print("YOLO model loaded successfully")
except Exception as e:
    print(f"Failed to load YOLO model: {e}. Running in simulation mode.")
    REAL_MODE = False

with open("slots.json", "r") as f:
    slots = json.load(f)

def process_frame(frame):

    if REAL_MODE:
        results = model(frame, verbose=False)
        detections = results[0].boxes.xyxy.cpu().numpy() if results[0].boxes else []
    else:
        detections = []

    occupied_slots = []
    free_slots = []

    for slot in slots:
        x, y, w, h = slot["x"], slot["y"], slot["w"], slot["h"]
        slot_box = [x, y, x+w, y+h]

        # If no detections (simulation), randomly mark occupancy
        if not REAL_MODE:
            is_occupied = random.choice([True, False])
        else:
            is_occupied = False
            for box in detections:
                bx1, by1, bx2, by2 = box[:4]
                if (bx1 < slot_box[2] and bx2 > slot_box[0] and
                    by1 < slot_box[3] and by2 > slot_box[1]):
                    is_occupied = True
                    break

        if is_occupied:
            occupied_slots.append(slot["id"])
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,0,255), 2)
            cv2.putText(frame, "Occupied", (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 2)
        else:
            free_slots.append(slot["id"])
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
            cv2.putText(frame, "Free", (x,y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

    return frame, occupied_slots, free_slots
