from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import json
import os

app = FastAPI(title="VidP Viewer")

# Montage des fichiers statiques (pour servir les vidéos et le CSS
app.mount("/static", StaticFiles(directory="static"), name="static")

# Configuration des templates HTML
templates = Jinja2Templates(directory="templates")

# --- Routes ---

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Affiche la page principale (Frontend)"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/videos")
async def get_videos():
    """API pour récupérer les métadonnées (Simule DynamoDB)"""
    try:
        with open('metadata.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        return [{"error": "metadata.json introuvable"}]

# Note: Pas besoin de route spécifique pour /videos/..., 
# FastAPI le gère automatiquement via app.mount("/static"...)