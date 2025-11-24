# On utilise NGINX, un serveur web très performant et léger [cite: 36]
FROM nginx:alpine

# On supprime la page d'accueil par défaut de NGINX
RUN rm -rf /usr/share/nginx/html/*

# On copie notre fichier index.html dans le dossier public du serveur
COPY index.html /usr/share/nginx/html/index.html

# NGINX écoute par défaut sur le port 80
EXPOSE 80