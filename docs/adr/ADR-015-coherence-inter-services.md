# ADR-015 — Cohérence inter-services et validation owner/project
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P2/P4

## Contexte
Aujourd’hui `task-service` accepte `owner_id` sans vérifier l’existence de l’utilisateur. Avec `project-service`, la cohérence devient plus critique.

## Décision proposée
- **Court terme** : validation synchrone REST avec timeout borné, erreurs explicites, circuit breaker simple.
- **Évolution** : événements d’intégration pour projections locales/read models quand nécessaire.

## Alternatives considérées
| Alternative | Avantage | Inconvénient |
|---|---|---|
| Pas de validation | Simple | Intégrité métier faible |
| Événements dès P2 | Découplage | Complexité prématurée |
| DB partagée | Jointures faciles | Anti-pattern microservices |

## Conséquences
- **Positives** : meilleure intégrité métier.
- **Négatives** : couplage runtime. Mitigation : timeout, fallback maîtrisé, idempotence, observabilité.

## Validation
- `owner_id`/`project_id` inexistant => 400/404 métier.
- Indisponibilité dépendance => comportement documenté (fail fast ou dégradé).
