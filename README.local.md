# WorldForge — Action-Conditioned Simulation Studio

WorldForge is an interactive generative world model simulator built with **Python (FastAPI)** and **React (Vite)**.

## Core Capabilities
- **Generative AI & Action-Conditioned Video Generation:** Synthesizes future warehouse frames conditioned on discrete `W / A / S / D` actions.
- **Computer Vision & Image Processing:** Spatial state tracking (`X, Y, Yaw, Zoom`), grid overlays, and feature/depth preview modes.
- **Model Architecture:** Video DiT Block, Action DiT Block, Shared Backbone, and Optional Reward Expert.
- **Live Performance Evaluation:** Real-time FPS, inference latency (ms), and frame trajectory timeline.

## Quick Start
1. **Backend:** `cd backend` -> `python -m uvicorn main:app --reload --port 8000`
2. **Frontend:** `cd frontend` -> `npm run dev`
