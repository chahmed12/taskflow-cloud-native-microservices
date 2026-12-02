# Contenu de présentation — Avancement (demain)

## Slide 1 — Contexte & positionnement
- **Sujet** : Déployer et administrer un service/application cloud-native à base de microservices.
- **État initial** : 0 avancement.
- **État présenté** : Avancement **Sprint 0→1** (rattrapage accéléré), pas projet final.
- **Message clé** : décisions structurantes + MVP déployable localement + roadmap.

## Slide 2 — Architecture cible / MVP
```text
Client -> API Gateway (Nginx)
             -> user-service (FastAPI) -> user-db (SQLite MVP / Postgres cible)
             -> task-service (FastAPI) -> task-db (SQLite MVP / Postgres cible)
```
- Microservices par domaine, database-per-service, gateway, conteneurs.
- Cible cloud-native : Kubernetes, observabilité, CI/CD.

## Slide 3 — Décisions d’architecture (ADR)
| Décision | Choix | Pourquoi | Compromis |
|---|---|---|---|
| Style | Microservices | Exigence sujet, séparation responsabilités | + complexité ops |
| Comms | REST/JSON | Simple, démo rapide | moins performant que gRPC |
| Données | DB par service | autonomie, faible couplage | cohérence distribuée plus tard |
| Entrée | API Gateway | routage, point unique | composant en plus |
| Packaging | Docker + Compose | reproductible | moins proche prod que K8s |
| Cible | K8s manifests draft | standard cloud-native | à valider sur cluster |

## Slide 4 — Décisions d’administration
| Domaine | Décision MVP | Cible |
|---|---|---|
| Déploiement | Docker Compose déclaratif | CI/CD + GitOps/K8s |
| Config | Env vars, `.env.example`, pas de secrets commités | Vault/Secrets Manager |
| Supervision | `/health`, probes K8s draft | Prometheus/Grafana/alerting |
| Logs | stdout/stderr, `docker compose logs` | Loki/ELK, corrélation ID |
| Backup | volumes + procédure backup/restore | backups automatisés/testés |
| Sécurité | seul gateway exposé | TLS, JWT/OIDC, RBAC, scans |
| Exploitation | runbook démarrage/diagnostic/incident | SLO/SLA, playbooks |

## Slide 5 — Démo / preuves
- `docker compose up --build -d`
- `GET /health`, `/users/health`, `/tasks/health`
- `POST /users/users` puis `GET /users/users`
- `POST /tasks/tasks` puis `GET /tasks/tasks`
- Artefacts : `docs/architecture.md`, `docs/administration.md`, `k8s/`, `scripts/smoke-test.ps1`

## Slide 6 — Limites et roadmap 2 semaines
**Limites assumées**
- AuthN/AuthZ non implémentée.
- SQLite MVP, pas PostgreSQL managé.
- Pas d’observabilité complète ni CI/CD production.
- K8s draft non déployé sur cloud.

**Roadmap**
- **S1** : PostgreSQL/service, migrations, tests, CI, JWT.
- **S2** : Prometheus/Grafana/Loki, K8s cloud, TLS, secrets, backups auto.

## Script oral (30–45s)
> « Nous partons d’un état initial à zéro. Plutôt que simuler un historique, nous présentons un avancement Sprint 0→1 : nous avons défini l’architecture microservices cible, pris les décisions d’architecture et d’administration clés, et livré un MVP déployable localement avec gateway, deux services, health checks, et manifests Kubernetes draft. Les limites sont identifiées, et la roadmap couvre l’industrialisation : sécurité, observabilité, CI/CD et déploiement cloud. »