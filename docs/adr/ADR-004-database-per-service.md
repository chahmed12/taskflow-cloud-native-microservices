# ADR-004 — Database-per-service
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0

## Contexte
Un anti-pattern microservices courant est la base partagée, qui crée un couplage fort.

## Décision
Chaque microservice métier possède sa base/son schéma. Aucun autre service n’accède directement à ses tables. Les échanges passent par API ou événements.

## Alternatives considérées
| Alternative | Raison du rejet |
|---|---|
| Base PostgreSQL partagée | Couplage schéma, déploiements interdépendants |
| DB partagée avec schémas séparés | Mieux, mais risque de contournement ; acceptable transitoire seulement |

## Conséquences
- **Positives** : autonomie, évolutivité, déploiement indépendant.
- **Négatives** : jointures cross-domaines impossibles, cohérence distribuée.
- **Mitigation** : ADR-015 (cohérence), ADR-019 (read model reporting).

## Validation
- P0 : volumes SQLite distincts `user-data`, `task-data`.
- P2 : instances/DB Postgres distinctes par service.
