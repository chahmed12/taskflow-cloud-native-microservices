# ADR-011 — Sécurité progressive MVP → cible
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0/P3

## Contexte
Le MVP doit être livré vite, mais le sujet inclut l’administration ; la sécurité ne peut pas être ignorée.

## Décision
Approche progressive :
- **MVP** : gateway seul exposé, réseau interne, pas de secrets commités, validation input basique.
- **Cible** : JWT/OIDC, RBAC, TLS, rate limiting, scan vulnérabilités, gestion secrets.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Sécurité complète P0 | Risque de bloquer la livraison MVP |
| Reporter toute sécurité | Non défendable en administration |

## Conséquences
- **Positives** : équilibre délai/sécurité.
- **Négatives** : MVP non production-ready.
- **Mitigation** : documenter limites, prioriser P3.

## Validation
- P0 : pas d’exposition directe services.
- P3 : auth active, tests 401/403.
- P6 : scan images.
