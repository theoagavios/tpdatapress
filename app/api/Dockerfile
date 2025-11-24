# --- Étape 1 : Le "Builder" (Cuisine) ---
# On utilise une image Python légère pour préparer les ingrédients
FROM python:3.9-slim as builder

# On se place dans un dossier de travail
WORKDIR /app

# On copie la liste des dépendances
COPY requirements.txt .

# On installe les librairies dans un dossier local (/install)
# Cela permet de ne garder que le nécessaire pour la suite
RUN pip install --prefix=/install -r requirements.txt

# --- Étape 2 : Le "Runtime" (Salle à manger) ---
# On repart d'une image propre et légère pour l'exécution finale
# C'est ça le "Multi-stage" demandé dans le TP [cite: 34]
FROM python:3.9-slim

WORKDIR /app

# On copie les librairies installées à l'étape précédente
COPY --from=builder /install /usr/local

# On copie notre code source (app.py)
COPY app.py .

# SÉCURITÉ : On crée un utilisateur "non-root" pour lancer l'app [cite: 34]
# C'est une bonne pratique exigée dans le TP pour limiter les risques.
RUN useradd -m datapressuser
USER datapressuser

# On indique que l'app écoute sur le port 5000
EXPOSE 5000

# La commande de démarrage
CMD ["python", "app.py"]