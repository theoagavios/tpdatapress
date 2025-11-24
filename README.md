# 📄 POC DataPress : Modernisation de l'Infrastructure (Docker & Kubernetes)

**Mission de Consulting :** Conception et mise en place d'un Proof of Concept pour l'environnement de Recette DataPress.

---

## 1. Contexte et Problématique Client 🚨

### Problème Initial
[cite_start]La plateforme interne de DataPress (Front, API, Base de données, Scripts) était entièrement hébergée sur un **seul serveur**[cite: 3, 4]. [cite_start]Cette architecture monolithique créait un **Point de Défaillance Unique** (SPOF), rendant toute la plateforme indisponible en cas de panne[cite: 6]. [cite_start]De plus, les mises à jour du Front ou de l'API entraînaient souvent une coupure de service [cite: 7][cite_start], et il était difficile de tester de nouvelles versions sans impacter les utilisateurs[cite: 8].

### Objectifs du POC
[cite_start]L'objectif était de profiter du renouvellement de l'infrastructure pour moderniser les pratiques de déploiement [cite: 10] [cite_start]en utilisant un **échantillon représentatif** des services[cite: 78]:
1.  [cite_start]**Séparation des Couches** : Séparer clairement le Front et l'API[cite: 73].
2.  [cite_start]**Modernisation** : Utiliser **Docker** et **Kubernetes** pour une architecture plus robuste[cite: 75].
3.  [cite_start]**Fiabilité** : Disposer d’un environnement de **recette** fiable pour les tests[cite: 74].

---

## 2. Architecture Proposée et Justification

### A. Mode Développement Local (Docker Compose)
* [cite_start]**Objectif** : Fournir un mode d'exécution facile pour les développeurs sur leurs machines locales[cite: 62].
* [cite_start]**Structure** : Un fichier `docker-compose.yml` lance le service `api` et le service `front` sur un réseau dédié[cite: 24, 25].
* **Lancement** : L'ensemble est démarrable via une seule commande (`docker compose up`).

### B. Mode Recette (Kubernetes)
* **Objectif** : Déployer un environnement fiable et redondant, reproduisant les conditions de production futures.
* [cite_start]**Structure** : Tous les objets sont isolés dans un **Namespace dédié** (`datapress-recette`)[cite: 28].
    * [cite_start]**API** : Déploiement avec **2 réplicas minimum** [cite: 29][cite_start], exposé par un **Service ClusterIP** (interne)[cite: 30].
    * [cite_start]**Front** : Déploiement standard, exposé par un **Service NodePort** (pour l'accès externe, à des fins de POC)[cite: 32].

---

## 3. Décisions Techniques Clés du Déploiement

| Décision Technique | Exigence / Source | Justification & Bénéfice |
| :--- | :--- | :--- |
| **Images Multi-Stage** | [cite_start]Exigence du TP[cite: 21]. | Optimisation : permet de créer une image runtime légère et propre, sans les outils de build. |
| **Utilisateur Non-Root** | [cite_start]Exigence de sécurité du TP[cite: 21]. | Sécurité : l'API tourne sous un utilisateur avec des privilèges limités, réduisant le risque en cas de faille. |
| **Probes (Readiness & Liveness)** | [cite_start]Exigence K8s sur `/health`[cite: 29, 66]. | Fiabilité : garantit que Kubernetes maintient l'API **vivante** (relance si plantage) et **prête** (reçoit le trafic uniquement quand elle est opérationnelle). |
| **ConfigMap / Secret** | [cite_start]Exigence K8s pour configuration[cite: 34, 35]. | Séparation des environnements : le **ConfigMap** gère les paramètres non sensibles (messages, URLs) et le **Secret** gère les données sensibles (mots de passe) en dehors du code source. |
| **Ressources K8s** | [cite_start]Exigence K8s pour la mémoire[cite: 29]. | Stabilité : les `requests` (minimum garanti) et `limits` (maximum autorisé) empêchent l'API d'épuiser les ressources du nœud. |

---

## 4. Guide d'Exploitation et de Lancement

### A. Démarrer l'environnement de développement (Local)
1.  Assurez-vous que Docker est lancé.
2.  Placez-vous à la racine du dépôt.
3.  Lancez les services :
    ```bash
    docker compose up --build
    ```
4.  **Accès Front :** `http://localhost:8080` (Le Front contactera l'API via le nom de service interne).

### B. Déployer sur Kubernetes (Environnement Recette)
Les images doivent être construites localement et chargées dans le cluster (ou poussées vers un registre public).

1.  **Construire et taguer les images :**
    ```bash
    docker build -t datapress-api:1.0 ./app/api
    docker build -t datapress-front:1.0 ./app/front
    ```
2.  **Charger les images dans Kind/Minikube** (Si vous utilisez un cluster local isolé) :
    ```bash
    kind load docker-image datapress-api:1.0 datapress-front:1.0 --name <Nom_du_cluster>
    ```
3.  **Déploiement :** Appliquez tous les manifests du dossier `k8s/` :
    ```bash
    kubectl apply -f k8s/
    ```

### C. Vérification du Statut K8s
1.  **Vérifier le statut général :**
    ```bash
    kubectl get all -n datapress-recette
    ```
    *(Attendu : 2 Pods API et 1 Pod Front en statut `Running`)*
2.  **Accès Externe (Front) :**
    ```bash
    http://localhost:30080 
    ```
    *(Si le NodePort 30080 a été utilisé)*

---

## 5. Limites du POC et Pistes d'Amélioration

| Limite Actuelle du POC | Recommandation pour la Migration Production |
| :--- | :--- |
| **Exposition du Front** (Service NodePort) | [cite_start]Remplacer le NodePort par un **Ingress Controller** (ex: NGINX) avec un **chiffrement TLS** (HTTPS)[cite: 48]. |
| **Absence de Scaling** | [cite_start]Implémenter l'**Horizontal Pod Autoscaler (HPA)** pour ajuster automatiquement le nombre de réplicas API en fonction de la charge[cite: 48]. |
| **Sécurité Réseau** | Mettre en place des **NetworkPolicies** pour isoler les communications (ex: empêcher le Front d'accéder à la DB directement). |
| **Observabilité** | Déployer une stack **Prometheus/Grafana** pour un monitoring avancé des ressources et des performances métiers. |