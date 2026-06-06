import sys
import os

print("Starting test...", flush=True)

try:
    print("Importing Flask...", flush=True)
    from flask import Flask, render_template, Response
    print("Flask imported successfully", flush=True)
    
    print("Importing cv2...", flush=True)
    import cv2
    print("cv2 imported successfully", flush=True)
    
    print("Importing numpy...", flush=True)
    import numpy as np
    print("numpy imported successfully", flush=True)
    
    print("Importing parking_detector...", flush=True)
    from parking_detector import process_frame
    print("parking_detector imported successfully", flush=True)
    
    print("Creating Flask app...", flush=True)
    app = Flask(__name__)
    print("Flask app created successfully", flush=True)
    
    print("Initializing camera...", flush=True)
    camera = cv2.VideoCapture(0)
    print("Camera initialized", flush=True)
    
    print("Running Flask app...", flush=True)
    app.run(debug=True, host='127.0.0.1', port=5000)
    
except Exception as e:
    print(f"Error: {e}", flush=True)
    import traceback
    traceback.print_exc()
