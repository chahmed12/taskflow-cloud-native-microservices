# Plan complet du projet — TaskFlow

## 1. Contexte
- **Sujet** : Déployer et administrer un service/application cloud-native à base de microservices.
- **État initial** : 0 avancement.
- **État actuel (baseline)** : MVP Sprint 0→1 dans le repo — `user-service`, `task-service`, `api-gateway`, Docker Compose, K8s draft, docs architecture/admin, smoke test.
- **Positionnement** : avancement honnête, incrémental, défendable ; pas d’historique simulé.

## 2. Objectif final
Livrer TaskFlow multi-microservices (identity, project, task, notification, reporting, gateway), déployé et administrable en cloud-native, avec décisions d’architecture et d’administration tracées.

## 3. Principes de pilotage
- Incréments petits et vérifiables ; chaque phase a un DoD.
- Toute décision structurante = ADR ou décision admin documentée.
- Priorité au flux démontrable : déployer, sécuriser, observer, administrer.
- Ne jamais exposer de secret ; ne pas prétendre une capacité non validée.

## 4. Roadmap par phases

| Phase | Durée | Objectif | Tâches clés | Livrables | Décisions | DoD / Validation |
|---|---:|---|---|---|---|---|
| **P0 — Baseline (fait)** | fait | MVP démontrable | 2 services + gateway, Compose, K8s draft, ADR/ADM initiaux, smoke test | Repo MVP, docs | ADR-001..012 | `py_compile` OK, `compose config` OK, démo locale à confirmer |
| **P1 — Stabilisation** | J1-J2 | Rendre le MVP fiable | Corriger `compose up`, erreurs JSON normalisées, request-id logs, OpenAPI, tests pytest, préfixe `/api/v1`, nettoyage README | Compose stable, `tests/`, OpenAPI | ADR-013, ADM-13 | smoke test + tests verts; `docker compose up` stable |
| **P2 — Données réelles** | J3-J4 | Persistance production-like | Migrer SQLite → PostgreSQL par service, Alembic, seed, pagination, backup/restore, règle `owner_id` | Compose/K8s Postgres, migrations | ADR-014, ADR-015, ADM-14 | données persistent après restart; backup/restore testé |
| **P3 — Identité & sécurité** | J5-J6 | Sécuriser l’accès | Évoluer `user-service` → `identity-service`, JWT/OIDC, RBAC simple, CORS/rate limit, secrets, TLS cible | Auth, policies, secrets templates | ADR-016, ADM-15 | 401/403/200 corrects; aucun secret commité |
| **P4 — Extension domaine** | J7-J9 | Passer à plusieurs microservices | Ajouter `project-service`, adapter `task-service` (project_id, assignation), contrat inter-service, gateway routes | 4 services métier + gateway | ADR-002 révisé, ADR-017 | CRUD projets/tâches via gateway; contrats API stables |
| **P5 — Async & nouveaux services** | J10-J12 | Découplage et valeur ajoutée | Ajouter RabbitMQ, outbox/events, `notification-service`, `reporting-service` (read model), consommateurs idempotents | Broker, events, 2 nouveaux services | ADR-018, ADR-019 | événement task.created → notification + KPI mis à jour; doublon ignoré |
| **P6 — CI/CD & packaging** | J13-J14 | Industrialiser livraison | GitHub Actions lint/test/build/scan/push, GHCR, SemVer tags, Kustomize/Helm léger, envs dev/stage | `.github/workflows`, images, manifests paramétrés | ADR-020, ADM-16 | pipeline PR/main vert; image pullable; rollback documenté |
| **P7 — Kubernetes & admin** | J15-J17 | Déploiement cloud-native | kind/minikube puis cloud optionnel, Namespace, ConfigMap/Secret/PVC/Ingress, probes, resources, HPA, rolling update | K8s validé, Ingress TLS, runbook K8s | ADR-021, ADM-17 | déploiement reproductible; rollout/rollback testé |
| **P8 — Observabilité & résilience** | J18-J19 | Exploitabilité production | Prometheus, Grafana, Loki, Alertmanager, dashboards, alertes, OpenTelemetry optionnel, retries/timeouts/circuit breaker | Stack obs, SLO, runbooks incidents | ADR-022, ADM-18 | alerte panne simulée; dashboard visible; incident runbook exécuté |
| **P9 — Finalisation** | J20-J21 | Clôture soutenable | Tests e2e, test charge simple, revue sécurité, doc finale, démo scriptée, slides, backlog résiduel | Rapport, démo, dossier final | Tous ADR/ADM à jour | DoD final validé; démo bout en bout |

> Durées indicatives pour un planning soutenu ; à ajuster selon taille équipe, exigences cours et cible cloud.

## 5. Backlog priorisé

### Must (minimum soutenable)
- Compose stable, PostgreSQL/service, migrations.
- Auth JWT gateway, RBAC simple, secrets hors Git.
- 4+ composants (gateway + 3 services métier minimum) avec DB-per-service.
- CI lint/test/build/scan.
- K8s validé (kind minimum), probes/resources, Ingress ou NodePort documenté.
- Logs + health + métriques minimales.
- Runbooks deploy/rollback/backup/incident.
- Docs ADR + architecture + administration à jour.

### Should
- RabbitMQ + notification-service.
- reporting-service/read model.
- Prometheus/Grafana/Loki/alertes.
- TLS, rate limiting, HPA.
- OpenAPI complète et tests contrat.

### Could
- OpenTelemetry tracing distribué.
- OIDC/Keycloak complet.
- Canary/blue-green, service mesh.
- Terraform IaC, multi-env cloud.

## 6. Décisions à prendre (ouvertes)

| Sujet | Option A | Option B | Recommandation MVP+ |
|---|---|---|---|
| Cible K8s | kind/minikube | AKS/EKS/GKE | kind pour démo, cloud si accès |
| Gateway | Nginx | Traefik/Kong | Nginx MVP, Traefik si besoin dynamique |
| Auth | JWT simple gateway | Keycloak OIDC | JWT simple puis OIDC extension |
| Broker | RabbitMQ | Kafka | RabbitMQ (simple, suffisant) |
| Packaging K8s | Kustomize | Helm | Kustomize simple, Helm si multi-env |
| Cohérence owner/project | Validation sync REST | Event-driven | Sync simple + timeout; async en extension |

## 7. Risques et mitigations

| Risque | Prob. | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Scope trop ambitieux | Élevée | Élevé | Prioriser Must, couper Could, livrer par paliers | Lead |
| Docker/K8s local instable | Moyenne | Élevé | kind/minikube léger, scripts, captures backup | DevOps |
| Couplage inter-services | Moyenne | Moyen | DB-per-service, contrats API, timeouts, ADR-015/017 | Archi |
| Fuite secrets | Faible | Élevé | `.env.example`, secrets K8s/Vault, scan, revue | Tous |
| Dérive doc/code | Moyenne | Moyen | ADR/ADM mis à jour par PR/phase | Tous |
| Temps CI/CD/cloud | Moyenne | Moyen | GitHub Actions + GHCR, démo locale K8s acceptable | DevOps |

## 8. RACI (adapter si solo)

| Domaine | Responsable | Livrables |
|---|---|---|
| Architecture & ADR | Lead archi | `docs/adr/*`, diagrammes, décisions |
| Backend services | Dev backend | services, APIs, tests, migrations |
| Infra & déploiement | DevOps | Docker, K8s, CI/CD, registry |
| Administration & SRE | Ops/SRE | runbooks, monitoring, backup, alertes |
| Qualité & démo | Tous | tests e2e, smoke, slides, rapport |

## 9. Jalons
- **M1** : MVP stable + `/api/v1` + tests + Postgres.
- **M2** : Auth + 4 services métier + gateway sécurisé.
- **M3** : Broker + notification/reporting + CI/CD.
- **M4** : K8s validé + observabilité + démo finale.

## 10. Structure cible du repo

```text
.
├── docs/
│   ├── but-final.md
│   ├── plan-projet.md
│   ├── architecture.md
│   ├── administration.md
│   ├── administration-cible.md
│   ├── adr/README.md, ADR-001...md
│   └── runbooks/
├── services/
│   ├── identity-service/
│   ├── project-service/
│   ├── task-service/
│   ├── notification-service/
│   └── reporting-service/
├── gateway/
├── infrastructure/
│   ├── docker-compose.yml
│   ├── k8s/ ou k8s/base+overlays
│   └── monitoring/
├── .github/workflows/
└── scripts/
```
