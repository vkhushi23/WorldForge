from pathlib import Path
import time
from typing import Dict

import numpy as np
from PIL import Image, ImageDraw


class WorldFrameGenerator:
    def __init__(self, output_dir: Path, target_size: tuple[int, int] = (768, 432)):
        self.output_dir = output_dir
        self.target_size = target_size
        self.sessions: Dict[str, Dict[str, object]] = {}

    def initialize_session(self, session_id: str, image_path: Path) -> Dict[str, object]:
        t0 = time.perf_counter()
        with Image.open(image_path) as img:
            rgb = img.convert("RGB").resize(self.target_size, Image.Resampling.LANCZOS)

        filename = f"{session_id}_step_0.png"
        out_path = self.output_dir / filename
        rgb.save(out_path, format="PNG")

        state = {"x": 0.0, "y": 0.0, "yaw": 0.0, "zoom": 1.0, "step": 0}
        self.sessions[session_id] = {
            "current_image": rgb,
            "state": state,
        }

        latency_ms = round((time.perf_counter() - t0) * 1000, 2)
        return {"filename": filename, "latency_ms": latency_ms, "state": state}

    def _transform_frame(self, img: Image.Image, state: Dict[str, float], action_name: str) -> Image.Image:
        w, h = self.target_size
        arr = np.asarray(img, dtype=np.float32)

        zoom = float(state["zoom"])
        shift_x = int(state["x"] * 18)
        shift_y = int(state["y"] * 12)

        effective_zoom = max(0.85, min(1.85, zoom))
        crop_w = max(120, int(w / effective_zoom))
        crop_h = max(80, int(h / effective_zoom))

        cx = max(crop_w // 2, min(w - crop_w // 2, (w // 2) + shift_x))
        cy = max(crop_h // 2, min(h - crop_h // 2, (h // 2) + shift_y))

        left = cx - crop_w // 2
        top = cy - crop_h // 2
        right = left + crop_w
        bottom = top + crop_h

        cropped = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).crop((left, top, right, bottom))
        next_img = cropped.resize((w, h), Image.Resampling.BICUBIC)

        if action_name in {"TURN_LEFT", "TURN_RIGHT"}:
            tint = np.array([1.01, 1.0, 1.02] if action_name == "TURN_LEFT" else [1.02, 1.0, 0.99], dtype=np.float32)
            tinted_arr = np.clip(np.asarray(next_img, dtype=np.float32) * tint, 0, 255).astype(np.uint8)
            next_img = Image.fromarray(tinted_arr)

        draw = ImageDraw.Draw(next_img)
        hud_text = (
            f"STEP {int(state['step'])} | {action_name} | "
            f"X:{state['x']:.1f} Y:{state['y']:.1f} YAW:{state['yaw']:.0f} ZOOM:{state['zoom']:.2f}x"
        )
        draw.rectangle([12, h - 34, len(hud_text) * 7 + 22, h - 10], fill=(10, 15, 28))
        draw.text((18, h - 28), hud_text, fill=(140, 220, 255))
        return next_img

    def generate_next_frame(self, session_id: str, action_code: Dict[str, object]) -> Dict[str, object]:
        if session_id not in self.sessions:
            raise KeyError(session_id)

        session = self.sessions[session_id]
        state = dict(session["state"])  # type: ignore[arg-type]
        current_img: Image.Image = session["current_image"]  # type: ignore[assignment]

        action_name = str(action_code["action"])
        state["step"] = int(state["step"]) + 1

        if action_name == "MOVE_FORWARD":
            state["y"] = round(float(state["y"]) + 1.0, 2)
            state["zoom"] = round(min(1.85, float(state["zoom"]) + 0.06), 2)
        elif action_name == "MOVE_BACKWARD":
            state["y"] = round(float(state["y"]) - 1.0, 2)
            state["zoom"] = round(max(0.85, float(state["zoom"]) - 0.06), 2)
        elif action_name == "TURN_LEFT":
            state["yaw"] = (float(state["yaw"]) - 15.0) % 360.0
            state["x"] = round(float(state["x"]) - 0.8, 2)
        elif action_name == "TURN_RIGHT":
            state["yaw"] = (float(state["yaw"]) + 15.0) % 360.0
            state["x"] = round(float(state["x"]) + 0.8, 2)

        next_img = self._transform_frame(current_img, state, action_name)
        filename = f"{session_id}_step_{int(state['step'])}.png"
        out_path = self.output_dir / filename
        next_img.save(out_path, format="PNG")

        session["current_image"] = next_img
        session["state"] = state

        return {"filename": filename, "step": int(state["step"]), "state": state}