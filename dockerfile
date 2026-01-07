FROM python:3.9-slim

WORKDIR /app

# Installation des dépendances
COPY requirements.txt .
# Si vous n'avez pas de fichier requirements.txt, décommentez la ligne ci-dessous :
RUN pip install fastapi "uvicorn[standard]" jinja2

# Copie des fichiers sources
COPY . .

# Exposition du port
EXPOSE 80

# Commande de lancement (Différente de Flask !)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]