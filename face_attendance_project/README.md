# Face Attendance Project

## Overview
Face Recognition + Location-based Attendance system.
- FastAPI service to enroll faces and mark attendance.
- SQLite local DB for testing.
- Streamlit dashboard to view and enroll images via UI.
- Dockerfile included for containerized deployment.

## Setup (local)
1. Create and activate virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
2. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Enroll faces (CLI) or via dashboard/API:
   ```bash
   python enroll.py --name "Alice" --image /path/to/alice1.jpg
   ```
4. Run API:
   ```bash
   python api.py
   # or
   uvicorn api:app --reload --host 0.0.0.0 --port 8000
   ```
5. Run dashboard:
   ```bash
   streamlit run dashboard.py
   ```

## Endpoints
- POST /enroll -> form: name (str), file (image)
- POST /mark_attendance -> form: file (image), latitude (float, optional), longitude (float, optional), meta (str, optional)
- GET /attendance -> returns recent attendance records

## Notes
- DeepFace may require additional system dependencies for some detectors/models (e.g., MTCNN). See DeepFace docs if install issues occur.
- For production, protect the API with authentication and consider storing embeddings (not raw images) to improve privacy.
