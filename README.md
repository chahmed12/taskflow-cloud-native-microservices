# Avancement — Application Cloud Native à base de Microservices

## Statut
**Avancement Sprint 0→1 (rattrapage accéléré)** — preuve de concept déployable localement, avec décisions d’architecture et d’administration documentées.  
Ce dépôt ne prétend pas représenter 2 semaines d’historique ; il présente un état initial crédible, vérifiable et industrialisable.

## Objectif du MVP
Démontrer une base cloud-native microservices minimale :
- `user-service` : gestion simple d’utilisateurs + `/health`
- `task-service` : gestion simple de tâches + `/health`
- `api-gateway` : point d’entrée unique (Nginx)
- Déploiement local reproductible via Docker Compose
- Cible Kubernetes documentée par manifests draft
- Décisions d’architecture et d’administration explicites

## Architecture (MVP)
```text
Client
  -> API Gateway (Nginx, :8080)
      -> /users/*  -> user-service (:8001) -> SQLite volume user-data
      -> /tasks/*  -> task-service (:8002) -> SQLite volume task-data
```

## Démarrage rapide
### Prérequis
- Docker Desktop / Docker Engine avec Compose v2
- Optionnel : `curl` ou Postman

### Lancer
```powershell
docker compose up --build -d
docker compose ps
```

### Vérifier
```powershell
curl http://localhost:8080/health
curl http://localhost:8080/users/health
curl http://localhost:8080/tasks/health
```

### Scénario démo
```powershell
# Créer un utilisateur
curl -X POST http://localhost:8080/users/users -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com"}'

# Lister les utilisateurs
curl http://localhost:8080/users/users

# Créer une tâche
curl -X POST http://localhost:8080/tasks/tasks -H "Content-Type: application/json" -d '{"title":"Préparer démo","owner_id":1}'

# Lister les tâches
curl http://localhost:8080/tasks/tasks
```

### Arrêter
```powershell
docker compose down
# Supprimer aussi les volumes (destructif)
docker compose down -v
```

## Structure
```text
.
├── README.md
├── docker-compose.yml
├── .env.example
├── docs/
│   ├── but-final.md
│   ├── plan-projet.md
│   ├── architecture.md
│   ├── administration.md
│   ├── administration-cible.md
│   ├── avancement-detaille.md
│   ├── presentation.md
│   ├── guide-interview.md
│   ├── TaskFlow-ADR-Plan.pdf
│   └── adr/
│       ├── README.md
│       └── ADR-001 ... ADR-022
├── gateway/
│   └── nginx.conf
├── services/
│   ├── user-service/
│   └── task-service/
├── k8s/
│   ├── namespace.yaml
│   ├── user-service.yaml
│   ├── task-service.yaml
│   └── gateway.yaml
└── scripts/
    ├── smoke-test.ps1
    └── generate_docs_pdf.py
```

## Décisions clés
- **Architecture** : microservices, DB-per-service logique, gateway, REST, conteneurs. Voir `docs/architecture.md`.
- **Administration** : config par env, health checks, logs stdout, runbook, backup/restore documentés. Voir `docs/administration.md`.
- **But final** : vision, services offerts, DoD. Voir `docs/but-final.md`.
- **Plan complet** : roadmap P0–P9, backlog, risques, jalons. Voir `docs/plan-projet.md`.
- **ADRs** : 22 décisions d’architecture (001–022). Voir `docs/adr/README.md`.
- **Administration cible** : matrice ADM cible, runbooks, SLO. Voir `docs/administration-cible.md`.
- **Guide d’entretien** : définitions + questions/réponses logiques, techniques et mises en situation. Voir `docs/guide-interview.md`.
- **Mémoire assistant** : consignes permanentes (définir les notions, fournir Q/R d’entretien). Voir `AGENTS.md`.
- **PDF consolidé** : but final + plan + ADRs. Voir `docs/TaskFlow-ADR-Plan.pdf`.
- **Détail d’exécution** : étapes réalisées, commandes, justification, limites. Voir `docs/avancement-detaille.md`.

## Limites assumées
- Authentification/autorisation non implémentée.
- SQLite utilisé pour MVP local ; cible production : PostgreSQL managé par service.
- Observabilité avancée (metrics/tracing/alerting) non branchée.
- CI/CD complet et déploiement cloud managé en roadmap.
- Tests automatisés limités au smoke test.

## Roadmap (2 semaines suivantes)
1. **Semaine 1** : PostgreSQL par service, migrations, tests API, CI GitHub Actions, JWT/auth.
2. **Semaine 2** : Observabilité (Prometheus/Grafana/Loki), déploiement K8s, secrets, TLS, backup automatisé.
