Set-Content -Path backend\main.py -Encoding UTF8 -Value @'
from pathlib import Path
import time
from typing import Literal
import uuid

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from models.action_encoder import ActionEncoder
from models.generation import WorldFrameGenerator
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent.parent
GENERATED_DIR = BASE_DIR / "generated_frames"
DATASET_DIR = BASE_DIR / "dataset"

GENERATED_DIR.mkdir(parents=True, exist_ok=True)
DATASET_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="WorldForge API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/frames", StaticFiles(directory=str(GENERATED_DIR)), name="frames")

action_encoder = ActionEncoder()
frame_generator = WorldFrameGenerator(output_dir=GENERATED_DIR)

class StepRequest(BaseModel):
    session_id: str
    action: Literal["MOVE_FORWARD", "MOVE_BACKWARD", "TURN_LEFT", "TURN_RIGHT"]

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "WorldForge Backend"}

@app.post("/api/upload-scene")
async def upload_scene(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload a valid image file.")
    ext = Path(file.filename or "scene.png").suffix.lower()
    if ext not in {".png", ".jpg", ".jpeg", ".webp"}:
        ext = ".png"
    session_id = str(uuid.uuid4())[:8]
    raw_path = DATASET_DIR / f"{session_id}_start{ext}"
    raw_path.write_bytes(await file.read())
    frame_info = frame_generator.initialize_session(session_id=session_id, image_path=raw_path)
    return {
        "session_id": session_id,
        "frame_url": f"http://127.0.0.1:8000/frames/{frame_info['filename']}",
        "step": 0,
        "latency_ms": frame_info["latency_ms"],
        "state": frame_info["state"],
    }

@app.post("/api/step")
def step_world(payload: StepRequest):
    start_ts = time.perf_counter()
    encoded_action = action_encoder.encode(payload.action)
    try:
        result = frame_generator.generate_next_frame(session_id=payload.session_id, action_code=encoded_action)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Session not found.") from exc
    latency_ms = round((time.perf_counter() - start_ts) * 1000, 2)
    return {
        "session_id": payload.session_id,
        "action": payload.action,
        "action_vector": encoded_action["vector"],
        "instruction": encoded_action["instruction"],
        "frame_url": f"http://127.0.0.1:8000/frames/{result['filename']}",
        "step": result["step"],
        "latency_ms": latency_ms,
        "state": result["state"],
    }
'@