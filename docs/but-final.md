# But final — TaskFlow

## Vision
Livrer **TaskFlow**, une application cloud-native de gestion de projets et de tâches pour équipes, construite en microservices, déployable, sécurisée et administrable de manière reproductible.

## Problème adressé
Fournir à une application cliente (web/mobile/autre service) une API unique pour :
- gérer les identités et l’accès ;
- organiser des projets et leurs membres ;
- créer, assigner et suivre des tâches ;
- notifier les acteurs des événements importants ;
- consulter des indicateurs d’avancement.

## Services offerts au client (cible finale)

| Service | Valeur client | Capacités finales |
|---|---|---|
| `identity-service` | Accès sécurisé | Inscription/login, JWT/OIDC, profil, rôles RBAC |
| `project-service` | Organisation du travail | CRUD projets, membres, échéances, ownership |
| `task-service` | Suivi opérationnel | CRUD tâches, statut `todo/doing/done`, priorité, assignation, filtres |
| `notification-service` | Réactivité | Notifications in-app/email sur événements (assignation, changement statut) |
| `reporting-service` | Pilotage | KPIs : tâches par statut/projet/utilisateur, avancement, read model |
| `api-gateway` | Point d’entrée unique | Routage `/api/v1/*`, auth, rate limit, TLS, CORS, erreurs normalisées |
| Plateforme d’administration | Fiabilité/exploitation | CI/CD, K8s, observabilité, alerting, backups, secrets, runbooks, rollback |

## Architecture cible (logique)

```text
Client Web/Mobile/API
  -> API Gateway (TLS, Auth, Rate limit)
      -> identity-service      -> identity_db
      -> project-service       -> project_db
      -> task-service          -> task_db
      -> notification-service  -> notification_db
      -> reporting-service     -> reporting_read_db

task-service/project-service --events--> Message Broker --> notification-service
                                                     --> reporting-service
```

## Critères de succès (Definition of Done)
- [ ] 5 microservices métier + gateway déployés sur K8s cible ; Compose local fonctionnel.
- [ ] Chaque service métier possède sa base PostgreSQL, migrations, et API `/api/v1` documentée (OpenAPI).
- [ ] Auth centralisée au gateway, RBAC simple, TLS en cible, secrets hors Git.
- [ ] Communication sync REST + async événementielle (broker) avec consommateurs idempotents.
- [ ] CI/CD : lint, tests, build, scan vulnérabilités, push images, déploiement automatisé.
- [ ] Observabilité : `/health` liveness/readiness, métriques, logs centralisés, dashboards, alertes.
- [ ] Administration : backup/restore testé, runbooks déploiement/incident/rollback, SLO initiaux.
- [ ] Documentation : ADR, architecture, administration, plan, démo reproductible.

## Hors périmètre (sauf extension)
- UI riche complète (priorité API/backend cloud-native).
- Multi-tenancy enterprise, facturation, workflow BPM complexe.
- Service mesh, canary avancé, multi-région active-active.
