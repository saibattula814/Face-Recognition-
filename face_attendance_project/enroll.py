# enroll.py
import os
import cv2
import argparse
from pathlib import Path

FACES_DIR = Path("faces_db")
FACES_DIR.mkdir(parents=True, exist_ok=True)

def save_image_for_person(name: str, image_path: str):
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("Image not found or unsupported format: {}".format(image_path))
    existing = list(FACES_DIR.glob(f"{name}_*.jpg"))
    idx = len(existing) + 1
    out = FACES_DIR / f"{name}_{idx}.jpg"
    cv2.imwrite(str(out), img)
    print(f"Saved: {out}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True, help="Person name (used as label)")
    parser.add_argument("--image", required=True, help="Path to image file")
    args = parser.parse_args()
    save_image_for_person(args.name, args.image)
