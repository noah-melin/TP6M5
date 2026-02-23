# --- 1. Importations ---
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import random

# --- 2. Création de l'application ---
app = FastAPI()

# --- 3. Configuration du CORS ---
origins = [
    "http://localhost:5500",
    "http://127.0.0.1:5500",
    "http://user18-appli1.bts-lp2i.fr",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 4. Définition des Routes (Endpoints) ---

# MODIFICATION : On renvoie le fichier index.html à la racine
@app.get("/")
async def read_index():
    return FileResponse('index.html')

# Route de l'API
@app.get("/api/status")
def get_api_status():
    status_possibles = ["En Ligne", "Hors Ligne"]
    statut_aleatoire_srv01 = random.choice(status_possibles)
    statut_aleatoire_cam01 = random.choice(status_possibles)
    return {"srv01": statut_aleatoire_srv01, "cam01": statut_aleatoire_cam01}

# --- 5. Montage des fichiers statiques ---
# INDISPENSABLE : permet de charger le CSS et le JS (ex: main.js)
# Cette ligne doit TOUJOURS être à la fin du fichier.
app.mount("/", StaticFiles(directory="."), name="static")