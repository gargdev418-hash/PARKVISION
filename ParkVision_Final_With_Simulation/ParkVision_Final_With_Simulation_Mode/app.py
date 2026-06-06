from flask import Flask, render_template, Response
import cv2
import numpy as np
import os
from parking_detector import process_frame

app = Flask(__name__)

camera = cv2.VideoCapture(0)

def generate_frames():
    while True:
        success, frame = camera.read()

        if not success:
            # Create blank frame for simulation fallback
            frame = 255 * np.ones((600,1000,3), dtype=np.uint8)

        frame, occupied, free = process_frame(frame)

        total = len(occupied) + len(free)

        cv2.putText(frame, f"Total Slots: {total}", (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,0), 2)
        cv2.putText(frame, f"Occupied: {len(occupied)}", (20,70),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
        cv2.putText(frame, f"Free: {len(free)}", (20,100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,150,0), 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    app.run(debug=True)
