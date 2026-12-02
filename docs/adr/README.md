# Architecture Decision Records — TaskFlow

Ce dossier trace les décisions d’architecture structurantes. Les décisions d’administration associées sont référencées dans `docs/administration.md` et `docs/administration-cible.md`.

## Statuts
- **Proposé** : à valider avant implémentation.
- **Accepté** : retenu et appliqué (ou en cours d’application).
- **Remplacé** : supplanté par un ADR plus récent.
- **Déprécié** : non applicable.
- **Rejeté** : étudié puis non retenu.

## Index

| ID | Titre | Statut | Date | Phase |
|---|---|---|---|---|
| [ADR-001](ADR-001-architecture-microservices.md) | Adopter une architecture microservices | Accepté | 2026-05-21 | P0 |
| [ADR-002](ADR-002-decoupage-domaines.md) | Découper par domaines métier | Accepté (MVP), évolutif | 2026-05-21 | P0/P4 |
| [ADR-003](ADR-003-communication-rest-sync.md) | Communication REST/JSON synchrone | Accepté | 2026-05-21 | P0 |
| [ADR-004](ADR-004-database-per-service.md) | Database-per-service | Accepté | 2026-05-21 | P0 |
| [ADR-005](ADR-005-stockage-mvp-sqlite-cible-postgres.md) | SQLite MVP, PostgreSQL cible | Accepté | 2026-05-21 | P0/P2 |
| [ADR-006](ADR-006-api-gateway.md) | API Gateway comme point d’entrée unique | Accepté | 2026-05-21 | P0 |
| [ADR-007](ADR-007-conteneurisation-docker.md) | Conteneurisation Docker par service | Accepté | 2026-05-21 | P0 |
| [ADR-008](ADR-008-orchestration-compose-k8s.md) | Docker Compose MVP, Kubernetes cible | Accepté | 2026-05-21 | P0/P7 |
| [ADR-009](ADR-009-configuration-externalisee.md) | Configuration externalisée et secrets hors code | Accepté | 2026-05-21 | P0 |
| [ADR-010](ADR-010-observabilite-minimale-cible.md) | Observabilité minimale puis complète | Accepté | 2026-05-21 | P0/P8 |
| [ADR-011](ADR-011-securite-progressive.md) | Sécurité progressive MVP → cible | Accepté | 2026-05-21 | P0/P3 |
| [ADR-012](ADR-012-admin-runbook-operabilite.md) | Administrabilité par runbooks et healthchecks | Accepté | 2026-05-21 | P0 |
| [ADR-013](ADR-013-versioning-api-openapi.md) | Versioning API et contrats OpenAPI | Proposé | 2026-05-21 | P1 |
| [ADR-014](ADR-014-postgresql-migrations.md) | PostgreSQL par service et migrations | Proposé | 2026-05-21 | P2 |
| [ADR-015](ADR-015-coherence-inter-services.md) | Cohérence inter-services et validation owner/project | Proposé | 2026-05-21 | P2/P4 |
| [ADR-016](ADR-016-auth-gateway-jwt-rbac.md) | Authentification centralisée JWT/RBAC au gateway | Proposé | 2026-05-21 | P3 |
| [ADR-017](ADR-017-evolution-multi-microservices.md) | Évolution vers 5 microservices métier + gateway | Proposé | 2026-05-21 | P4/P5 |
| [ADR-018](ADR-018-messaging-async-evenements.md) | Messaging async et événements métier | Proposé | 2026-05-21 | P5 |
| [ADR-019](ADR-019-notification-reporting-read-model.md) | Notification et reporting en services dédiés | Proposé | 2026-05-21 | P5 |
| [ADR-020](ADR-020-cicd-registre-packaging.md) | CI/CD, registre d’images et packaging déploiement | Proposé | 2026-05-21 | P6 |
| [ADR-021](ADR-021-kubernetes-deploiement-cible.md) | Déploiement Kubernetes cible et stratégie de release | Proposé | 2026-05-21 | P7 |
| [ADR-022](ADR-022-observabilite-slo.md) | Observabilité production, alerting et SLO | Proposé | 2026-05-21 | P8 |

## Convention
Chaque ADR suit le format : Statut, Date, Contexte, Décision, Alternatives, Conséquences, Validation, Liens.
