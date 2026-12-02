# Documentation détaillée — Avancement réalisé

## 0. Principe de transparence
Ce document décrit **exactement** ce qui a été réalisé lors de la session de rattrapage. Il ne doit pas être présenté comme un historique de 2 semaines.  
Formulation recommandée : *« Nous avons transformé un état initial à 0 en un avancement Sprint 0→1, en produisant les décisions structurantes et un MVP déployable. »*

## 1. État initial
- **Constat** : aucun dépôt/prototype lié au devoir dans le workspace courant.
- **Contrainte** : avancement à présenter demain.
- **Risque** : simuler un historique ou prétendre un projet complet serait non crédible.
- **Décision** : produire un MVP minimal + documentation d’architecture/administration + roadmap.

## 2. Étape 1 — Cadrage technique

### Action
- Vérification des outils disponibles sur la machine.

### Commandes exécutées
```powershell
docker --version
python --version
node --version
git --version
```

### Résultat observé
- Docker `29.9.3`
- Python `3.11.5`
- Node `v24.14.0`
- Git `2.49.0.windows.1`

### Décision prise
- Utiliser **Python + FastAPI** pour rapidité d’implémentation.
- Utiliser **Docker Compose** pour déploiement local reproductible.
- Préparer **Kubernetes manifests draft** pour alignement cloud-native.
- Utiliser **SQLite** en MVP pour éliminer la dépendance à une DB externe pendant la démo.

### Justification
- Stack disponible localement, faible coût d’installation.
- FastAPI permet endpoints REST et `/health` rapidement.
- Compose donne une preuve d’exécution immédiate ; K8s montre la cible.

## 3. Étape 2 — Structure du dépôt

### Action
Création d’une arborescence claire séparant code, infra, documentation et scripts.

### Commande exécutée
```powershell
$base='C:\Users\MLAB\cloud-native-microservices-avancement'
$dirs=@('docs','gateway','services\user-service\app','services\task-service\app','k8s','scripts')
foreach($d in $dirs){ New-Item -ItemType Directory -Force -Path (Join-Path $base $d) | Out-Null }
```

### Arborescence créée
```text
cloud-native-microservices-avancement/
  docs/
  gateway/
  k8s/
  scripts/
  services/
    user-service/app/
    task-service/app/
```

### Justification
- Séparation des responsabilités : code service, gateway, déploiement, documentation.
- Facilite l’évolution vers CI/CD et déploiement Kubernetes.

## 4. Étape 3 — Documentation d’architecture

### Action
Rédaction de `docs/architecture.md`.

### Contenu produit
- Contexte et périmètre MVP/non-MVP.
- Diagramme Mermaid (Client → Gateway → Services → DB par service).
- Flux principaux.
- ADRs A1–A12 : style microservices, découpage, REST, DB-per-service, SQLite MVP, gateway, Docker, Compose, K8s cible, config env, observabilité minimale, sécurité MVP.
- Contrats API et modèle de données.
- Évolution cible.

### Justification
- Le sujet demande explicitement des **décisions d’architecture**.
- Les ADR rendent les choix défendables devant un enseignant/jury.

## 5. Étape 4 — Documentation d’administration

### Action
Rédaction de `docs/administration.md`.

### Contenu produit
- Décisions ADM-01 à ADM-12 : déploiement, config, secrets, supervision, logs, disponibilité, backup/restore, sécurité réseau, contrôle d’accès, runbook, traçabilité, livraison.
- Runbook : démarrage, santé, vérification fonctionnelle, logs, redémarrage, arrêt.
- Procédure backup/restore SQLite.
- Table de gestion d’incidents.
- Checklist avant démo.

### Justification
- Le sujet demande explicitement des **décisions d’administration**.
- Un runbook prouve la capacité à opérer le service, pas seulement à coder.

## 6. Étape 5 — Implémentation du `user-service`

### Action
Création de :
- `services/user-service/requirements.txt`
- `services/user-service/Dockerfile`
- `services/user-service/app/main.py`

### Fonctionnalités implémentées
- `GET /health` : état service + chemin DB.
- `GET /` : métadonnées service.
- `POST /users` : création utilisateur (nom, email).
- `GET /users` : liste utilisateurs.
- Persistance SQLite dans volume (`/data/user.db`).
- Validation basique : champs requis, unicité email, email contenant `@`.

### Choix techniques
- FastAPI + Pydantic : validation et sérialisation rapides.
- SQLite stdlib : pas de dépendance externe.
- Initialisation DB au démarrage (`init_db()`).
- Logging stdout via `logging`.

### Limites
- Pas de migration ORM (SQL brut simple).
- Pas d’authentification.
- Pas de pagination/filtrage avancé.

## 7. Étape 6 — Implémentation du `task-service`

### Action
Création de :
- `services/task-service/requirements.txt`
- `services/task-service/Dockerfile`
- `services/task-service/app/main.py`

### Fonctionnalités implémentées
- `GET /health`
- `GET /`
- `POST /tasks` : création tâche (`title`, `owner_id`, `status`).
- `GET /tasks` : liste tâches.
- SQLite volume (`/data/task.db`).
- Validation statut (`todo`, `doing`, `done`).

### Justification
- Deuxième domaine métier pour justifier l’architecture microservices.
- `owner_id` montre un lien logique inter-domaine sans couplage DB.

### Limite importante
- Le `task-service` ne vérifie pas l’existence de l’utilisateur via `user-service` en MVP.  
- Cible : validation synchrone ou événementielle, selon compromis cohérence/disponibilité.

## 8. Étape 7 — API Gateway

### Action
Création de `gateway/nginx.conf`.

### Règles de routage
- `/health` → réponse gateway.
- `/users/` → proxy vers `user-service:8001/`.
- `/tasks/` → proxy vers `task-service:8002/`.
- `/` → JSON descriptif des routes.

### Justification
- Point d’entrée unique, simplifie le client.
- Masque la topologie interne des services.
- Prépare l’ajout futur d’auth, rate limiting, TLS, CORS, observabilité.

## 9. Étape 8 — Orchestration Docker Compose

### Action
Création de `docker-compose.yml` et `.env.example`.

### Composants
- `user-service` : build local, port interne 8001, volume `user-data`, healthcheck.
- `task-service` : build local, port interne 8002, volume `task-data`, healthcheck.
- `api-gateway` : Nginx, port exposé `8080:80`, dépend des services healthy.
- Réseau `microservices-net`.

### Décisions d’administration intégrées
- `restart: unless-stopped`.
- Variables d’environnement pour config.
- Healthchecks HTTP.
- Volumes nommés pour persistance.

## 10. Étape 9 — Cible Kubernetes (draft)

### Action
Création des manifests dans `k8s/` :
- `namespace.yaml`
- `user-service.yaml`
- `task-service.yaml`
- `gateway.yaml`

### Contenu
- Namespace dédié.
- Deployments avec `replicas: 2` (cible), probes readiness/liveness.
- Services ClusterIP pour microservices, NodePort/Ingress-ready pour gateway selon besoin.
- ConfigMap pour configuration non sensible.

### Justification
- Montre la trajectoire cloud-native au-delà de Docker Compose.
- Rend crédible la partie “déploiement et administration”.

### Limite
- Manifests draft, non validés sur cluster réel dans cette session.
- Secrets, Ingress TLS, PVC managé, HPA à compléter.

## 11. Étape 10 — Vérification prévue

### Commandes de validation
```powershell
docker compose up --build -d
docker compose ps
.\scripts\smoke-test.ps1
```

### Critères de succès
- Gateway et services répondent `/health`.
- Création/liste utilisateur via gateway.
- Création/liste tâche via gateway.
- Logs accessibles.

## 12. Résumé “ce qui est fait / pas fait”

| Élément | État | Preuve |
|---|---:|---|
| Décisions d’architecture | Fait | `docs/architecture.md` |
| Décisions d’administration | Fait | `docs/administration.md` |
| 2 microservices + gateway | Fait | `services/*`, `gateway/*` |
| Docker Compose déployable | Fait | `docker-compose.yml` |
| K8s cible | Draft | `k8s/*.yaml` |
| Auth/RBAC | Non fait | Roadmap |
| Observabilité complète | Non fait | Roadmap |
| CI/CD complet | Non fait | Roadmap |
| Tests automatisés complets | Partiel | smoke test prévu |

## 13. Comment présenter honnêtement
> « Au départ, l’avancement était à 0. En une session de rattrapage, nous avons produit un avancement Sprint 0→1 : architecture cible, décisions d’architecture et d’administration, et un MVP microservices déployable localement via Docker Compose. Les éléments production (sécurité, observabilité, CI/CD, cloud managé) sont identifiés dans la roadmap. »