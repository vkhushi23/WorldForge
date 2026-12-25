# WorldForge Cloud Deployment Guide

## 1. Backend Deployment (Render)
- **Service Type:** Web Service
- **Root Directory:** `backend`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
- **CORS:** Allow the deployed Vercel frontend URL in `backend/main.py` (`CORSMiddleware`).

## 2. Frontend Deployment (Vercel)
- **Root Directory:** `frontend`
- **Framework Preset:** Vite
- **Build Command:** `npm run build`
- **Output Directory:** `dist`
- **Environment Variable:**
  - `VITE_API_URL` = `<your-render-backend-url>`

## 3. Pre-Deploy Checklist
- Verify `GET /health`, `POST /api/upload-scene`, and `POST /api/step` locally.
- Replace hardcoded `http://127.0.0.1:8000` URLs in `frontend/src/App.jsx` with `import.meta.env.VITE_API_URL || "http://127.0.0.1:8000"`.

## 4. Production Verification
- Render Health Check: `GET /health` or `/docs` returns 200 OK.
- CORS Check: `backend/main.py` allows the Vercel production domain.
- Vercel Env: `VITE_API_URL` is set without trailing slash, then redeployed.

## 5. Troubleshooting Quick Notes
- **404 on page refresh (Vercel):** Confirm `vercel.json` rewrite rule routes `/(.*)` to `/index.html`.
- **CORS error in browser:** Add the exact Vercel URL (no trailing slash) to `allow_origins` in `main.py`.
- **Stale API calls:** After updating `VITE_API_URL` in Vercel, trigger a fresh redeploy so Vite rebuilds `dist`.

## 6. Final Smoke Test
- Run `uvicorn main:app --reload` locally and confirm `/docs` responds.
- Run `npm run build` inside `frontend` and confirm zero bundler errors.
- Confirm `git status` is clean before tagging the demo release.

