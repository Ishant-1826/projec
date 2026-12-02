# Kisan Setu Cloud Deployment Guide

This repository is configured to deploy the **FastAPI + WebSocket backend** on **Render** or **Railway** and the **React (Vite) frontend** on **Vercel**.

---

## 1. Deploy Backend (Render — Recommended)

1. Sign in to [Render](https://render.com) and click **New + -> Blueprint** (or **New + -> Web Service**).
2. Connect the GitHub repository (`Ishant-1826/projec`, branch `main`).
3. Render automatically reads `render.yaml`:
   - **Build Command:** `pip install -r backend/requirements.txt`
   - **Start Command:** `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
   - **Health Check Path:** `/health`
4. *(Optional)* Add a managed PostgreSQL database and set `DATABASE_URL` in Render environment variables. If omitted, the app uses SQLite (`kisan_setu.db`) and seeds initial data automatically on startup.
5. Copy your live backend URL once deployed, e.g. `https://kisan-setu-api.onrender.com`.

### Alternative Backend: Railway
1. Sign in to [Railway](https://railway.app) and click **New Project -> Deploy from GitHub repo**.
2. Select `Ishant-1826/projec`. Railway uses `railway.json`, `Procfile`, and root `requirements.txt` automatically.
3. Generate a public domain under **Settings -> Networking** and copy the `https://...up.railway.app` URL.

---

## 2. Deploy Frontend (Vercel)

1. Sign in to [Vercel](https://vercel.com) and click **Add New... -> Project**.
2. Import `Ishant-1826/projec`.
3. Set **Root Directory** to `frontend` (Vercel reads `frontend/vercel.json`).
4. Under **Environment Variables**, add:
   - `VITE_API_URL` = your backend URL from Step 1 (for example `https://kisan-setu-api.onrender.com`, without a trailing slash).
   - WebSocket connections (`wss://.../ws/queue/{center_id}`) are automatically derived from `VITE_API_URL`.
5. Click **Deploy**.
6. *(Optional)* Restrict backend CORS by setting `ALLOWED_ORIGINS` on Render/Railway to your Vercel URL (e.g. `https://your-app.vercel.app`).
