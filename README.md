# VidP Viewer 🎬

Application web de visualisation de vidéos développée avec FastAPI.

## 📁 Structure du projet

```
visualisation/
├── app.py              # Application FastAPI principale
├── dockerfile          # Configuration Docker
├── metadata.json       # Métadonnées des vidéos (simule DynamoDB)
├── static/
│   └── videos/         # Dossier contenant les fichiers vidéos
├── templates/
│   └── index.html      # Interface utilisateur (Frontend)
└── README.md
```

## 🚀 Lancement de l'application

### Prérequis

- Python 3.9+
- pip

### Installation des dépendances

```bash
pip install fastapi uvicorn[standard] jinja2
```

### Lancement en mode développement

```bash
cd visualisation
uvicorn app:app --reload
```

L'application sera accessible sur : **http://127.0.0.1:8000**

### Options de lancement

| Option | Description |
|--------|-------------|
| `--reload` | Recharge automatique lors des modifications du code |
| `--host 0.0.0.0` | Rend le serveur accessible depuis d'autres machines |
| `--port 8080` | Change le port (8000 par défaut) |

**Exemple avec toutes les options :**
```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8080
```

---

## 🐳 Lancement avec Docker

### Construction de l'image

```bash
docker build -t vidp-viewer .
```

### Lancement du conteneur

```bash
docker run -p 80:80 vidp-viewer
```

L'application sera accessible sur : **http://localhost**

---

## 📡 Endpoints API

| Méthode | Route | Description |
|---------|-------|-------------|
| `GET` | `/` | Page principale (Dashboard) |
| `GET` | `/api/videos` | Récupère les métadonnées des vidéos (JSON) |
| `GET` | `/static/videos/{filename}` | Accès direct aux fichiers vidéos |

---

## 📝 Configuration

### Ajouter des vidéos

1. Placez vos fichiers vidéo dans le dossier `static/videos/`
2. Mettez à jour le fichier `metadata.json` avec les informations de la vidéo

### Format de metadata.json

```json
[
  {
    "id": "1",
    "title": "Ma vidéo",
    "filename": "ma_video.mp4",
    "description": "Description de la vidéo"
  }
]
```

---

## 🛠️ Technologies utilisées

- **FastAPI** - Framework web Python moderne et performant
- **Uvicorn** - Serveur ASGI
- **Jinja2** - Moteur de templates HTML
- **Docker** - Conteneurisation

---

## 📄 Licence

Projet académique - INF5141 Cloud Computing - Master 2 Data Science
