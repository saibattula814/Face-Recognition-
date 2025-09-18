# api.py
import io
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse
import uvicorn
from database import init_db, fetch_all
from attendance_module import process_frame_and_mark
from enroll import save_image_for_person
from pathlib import Path

app = FastAPI()
init_db()

@app.post("/enroll")
async def enroll(name: str = Form(...), file: UploadFile = File(...)):
    data = await file.read()
    tmp = Path("tmp_uploads")
    tmp.mkdir(exist_ok=True)
    outp = tmp / f"{name}_{file.filename}"
    outp.write_bytes(data)
    save_image_for_person(name, str(outp))
    return {"status": "enrolled", "name": name}

@app.post("/mark_attendance")
async def mark_attendance(latitude: float = Form(None), longitude: float = Form(None),
                          meta: str = Form(None), file: UploadFile = File(...)):
    data = await file.read()
    res = process_frame_and_mark(data, latitude=latitude, longitude=longitude, meta=meta)
    return JSONResponse(content=res)

@app.get("/attendance")
def get_attendance(limit: int = 100):
    rows = fetch_all(limit=limit)
    items = []
    for r in rows:
        items.append({
            "id": r[0], "name": r[1], "timestamp": r[2],
            "latitude": r[3], "longitude": r[4], "meta": r[5]
        })
    return {"count": len(items), "items": items}

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
