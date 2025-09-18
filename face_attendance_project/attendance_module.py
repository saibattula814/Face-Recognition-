# attendance_module.py
import os
import cv2
from datetime import datetime
from deepface import DeepFace
from database import insert_attendance
from typing import Optional
import numpy as np

FACES_DB = "faces_db/"
VERIFY_MODEL = "ArcFace"  # or Facenet
DEEPFACE_BACKEND = {"detector_backend": "mtcnn", "enforce_detection": False, "model_name": VERIFY_MODEL}

def _frame_to_bgr_image(frame_bytes) -> Optional[np.ndarray]:
    if isinstance(frame_bytes, bytes):
        arr = np.frombuffer(frame_bytes, np.uint8)
        img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        return img
    if isinstance(frame_bytes, np.ndarray):
        return frame_bytes
    raise ValueError("Unsupported frame format")

def recognize_face_from_frame(frame, threshold=0.4) -> Optional[str]:
    try:
        img = _frame_to_bgr_image(frame)
        if img is None:
            return None
        results = DeepFace.find(img_path = img, db_path = FACES_DB, **DEEPFACE_BACKEND)
        import pandas as pd
        if isinstance(results, list) and len(results) > 0:
            df = results[0]
        elif hasattr(results, 'shape'):
            df = results
        else:
            return None
        if df is None or df.shape[0] == 0:
            return None
        best = df.iloc[0]['identity']
        name = os.path.basename(best).split("_")[0]
        return name
    except Exception as e:
        print("Recognition error:", e)
        return None

def mark_attendance(name: str, latitude: float=None, longitude: float=None, meta: str=None):
    ts = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    insert_attendance(name, ts, latitude, longitude, meta)
    return {"status": "ok", "name": name, "timestamp": ts}

def process_frame_and_mark(frame, latitude: float=None, longitude: float=None, meta: str=None) -> dict:
    name = recognize_face_from_frame(frame)
    if not name:
        return {"status": "no_match"}
    res = mark_attendance(name, latitude, longitude, meta)
    return res
