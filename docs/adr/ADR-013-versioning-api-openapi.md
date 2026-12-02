# ADR-013 — Versioning API et contrats OpenAPI
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P1

## Contexte
L’évolution multi-services et multi-clients nécessite des contrats stables.

## Décision proposée
- Préfixer les endpoints métier par `/api/v1`.
- Exposer OpenAPI/Swagger par service.
- Normaliser les erreurs (`code`, `message`, `details`, `request_id`).

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Pas de versioning | Casse les clients à la première évolution |
| GraphQL | Surcoût et pas nécessaire pour CRUD pédagogique |

## Conséquences
- **Positives** : compatibilité, documentation, tests contrat.
- **Négatives** : discipline de versioning et dépréciation.

## Validation
- Specs OpenAPI accessibles.
- Gateway route `/api/v1/*`.
- Tests contrat basiques en CI.
