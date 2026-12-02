# ADR-006 — API Gateway comme point d’entrée unique
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0

## Contexte
Les clients ne doivent pas dépendre des adresses internes des microservices.

## Décision
Utiliser un API Gateway (Nginx au MVP) comme unique point d’entrée. Il route `/api/v1/*` (cible) ou `/users/*,/tasks/*` (MVP) vers les services internes.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Exposition directe des services | Simple mais couplage client/topologie, mauvaise sécurité |
| Traefik/Kong | Puissants, plus de config; Traefik option P3+ |
| Service mesh ingress | Trop lourd pour MVP |

## Conséquences
- **Positives** : routage central, futur auth/TLS/rate-limit/CORS/observabilité.
- **Négatives** : composant critique supplémentaire.
- **Mitigation** : healthcheck gateway, 2+ replicas en K8s, config déclarative.

## Validation
- P0 : `localhost:8080` route vers user/task.
- P3 : JWT/rate-limit au gateway.
- P7 : Ingress K8s/TLS.
