# ADR-002 — Découper par domaines métier
- **Statut** : Accepté (MVP), évolutif
- **Date** : 2026-05-21
- **Phase** : P0, révisé P4/P5

## Contexte
Il faut un découpage compréhensible, démontrable et évolutif. Le domaine doit être assez simple pour un MVP, assez riche pour justifier plusieurs microservices.

## Décision
- **MVP** : `user-service` (identité/propriétaire) et `task-service` (travail à suivre). Choix pédagogique : deux bounded contexts clairs, relation simple `task.owner_id`.
- **Cible** : `identity-service`, `project-service`, `task-service`, `notification-service`, `reporting-service`. Voir ADR-017.

## Alternatives considérées
| Alternative | Raison du rejet/report |
|---|---|
| Un seul service | Ne démontre pas le découpage microservices |
| Découpage fin immédiat (6+ services) | Trop risqué pour P0, dette d’intégration |
| Domaine fintech (type Klyntara) | Riche mais hors périmètre et risque de confusion avec projet existant |

## Conséquences
- **Positives** : MVP rapide, évolution naturelle vers plus de services.
- **Négatives** : migration `user-service` → `identity-service`, ajout `project_id` aux tâches.
- **Risques** : incohérence inter-domaines. Mitigation : ADR-015.

## Validation
- P0 : CRUD users/tasks via gateway.
- P4 : projets et tâches liés par contrats API.
- P5 : événements notification/reporting consommés.
