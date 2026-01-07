from ultralytics import YOLO
import cv2
from app.risk_engine import calculate_risk
from app.posture import is_unsafe_posture
from app.logger import log_incident
from app.zones import RESTRICTED_ZONES, is_inside_zone

model = YOLO("yolov8n.pt")

def detect_humans(frame):
    h, w, _ = frame.shape
    machine_center = (w // 2, h // 2)

    # Draw restricted zones
    for zone in RESTRICTED_ZONES:
        x1, y1, x2, y2 = zone
        cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
        cv2.putText(frame, "RESTRICTED ZONE", (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

    cv2.circle(frame, machine_center, 8, (0, 0, 255), -1)

    results = model(frame, stream=True)

    for result in results:
        for box in result.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])

            if cls_id == 0 and conf > 0.5:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                human_center = ((x1 + x2) // 2, (y1 + y2) // 2)

                distance, risk = calculate_risk(human_center, machine_center)
                unsafe_posture = is_unsafe_posture(x1, y1, x2, y2)

                # Zone violation check
                zone_violation = any(
                    is_inside_zone(human_center, zone)
                    for zone in RESTRICTED_ZONES
                )

                if unsafe_posture:
                    risk = min(100, risk + 25)

                if zone_violation:
                    risk = 100

                if risk >= 70:
                    log_incident(risk, distance, unsafe_posture)

                # Label & color
                if zone_violation:
                    color = (0, 0, 255)
                    label = "ZONE VIOLATION 100%"
                elif risk > 70:
                    color = (0, 0, 255)
                    label = f"DANGER {risk}%"
                elif risk > 30:
                    color = (0, 165, 255)
                    label = f"WARNING {risk}%"
                else:
                    color = (0, 255, 0)
                    label = f"SAFE {risk}%"

                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    return frame
