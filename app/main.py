from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import cv2
from app.detector import detect_humans
from app.analytics import get_summary, get_timeline

app = FastAPI()

def generate_frames():
    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = detect_humans(frame)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame_bytes
            + b"\r\n"
        )

@app.get("/")
def root():
    return {"message": "SafeVisionX analytics backend running"}

@app.get("/video")
def video_feed():
    return StreamingResponse(
        generate_frames(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )

@app.get("/analytics/summary")
def analytics_summary():
    return get_summary()

@app.get("/analytics/timeline")
def analytics_timeline():
    return get_timeline()
