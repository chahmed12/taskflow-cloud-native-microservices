# ADR-017 — Évolution vers 5 microservices métier + gateway
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P4/P5

## Contexte
Le MVP à 2 services prouve le principe, mais le projet cible doit illustrer une architecture microservices plus réaliste.

## Décision proposée
Cible métier :
1. `identity-service` — identité, auth, rôles.
2. `project-service` — projets, membres, périmètre.
3. `task-service` — tâches, statut, assignation.
4. `notification-service` — notifications issues d’événements.
5. `reporting-service` — KPIs/read model.

Plus `api-gateway` comme composant edge.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Rester à 2 services | Peu représentatif d’un système multi-domaines |
| Aller à 10+ services | Sur-découpage, risque fort pour délai/équipe |
| Ajouter file-service en priorité | Utile, mais moins central que notification/reporting |

## Conséquences
- **Positives** : meilleure couverture fonctionnelle et patterns cloud-native.
- **Négatives** : plus d’infra, tests d’intégration, observabilité, déploiement.
- **Mitigation** : phases P4/P5 incrémentales, Must/Should/Could.

## Validation
- P4 : identity/project/task/gateway opérationnels.
- P5 : notification/reporting consomment événements.
