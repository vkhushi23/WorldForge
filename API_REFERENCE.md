# WorldForge API Reference (FastAPI Backend)

Base URL: `http://127.0.0.1:8000`

## 1. Health Check
- **Endpoint:** `GET /health`
- **Purpose:** Checks whether the Python FastAPI AI engine is online and ready for the React dashboard.

## 2. Upload Starting Scene
- **Endpoint:** `POST /api/upload-scene`
- **Input:** `multipart/form-data` with image file (`JPG`, `PNG`, `WEBP`).
- **Response:** Returns `session_id`, initial `frame_url`, `step: 0`, `latency_ms`, and spatial `state` (`x`, `y`, `yaw`, `zoom`).

## 3. Action-Conditioned Step Generation
- **Endpoint:** `POST /api/step`
- **Payload:**
  ```json
  {
    "session_id": "SIM-WH-0129",
    "action": "MOVE_FORWARD",
    "strength": 0.75
  }