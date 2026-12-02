# ADR-019 — Notification et reporting en services dédiés
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P5

## Contexte
Les notifications et KPIs sont des besoins distincts du CRUD tâche/projet. Ils bénéficient d’un traitement async et de modèles de données adaptés.

## Décision proposée
- `notification-service` : consomme événements, stocke notifications, expose lecture/marquer-lu.
- `reporting-service` : consomme événements, maintient un read model/projections pour KPIs.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Mettre notifications dans task-service | Couplage, responsabilité mélangée |
| Calculer KPIs à la volée sur DBs métier | Couplage cross-DB, mauvais pattern |
| Un seul service “auxiliaire” | Possible, mais moins clair pédagogiquement |

## Conséquences
- **Positives** : séparation responsabilités, CQRS light pour reporting.
- **Négatives** : cohérence éventuelle, infra supplémentaire.

## Validation
- Création/assignation tâche génère notification.
- Dashboard/reporting reflète l’état après propagation (délai acceptable documenté).
