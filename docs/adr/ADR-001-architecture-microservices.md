# ADR-001 — Adopter une architecture microservices
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0

## Contexte
Le sujet demande de déployer et administrer une application cloud-native à base de microservices. Le projet partait de 0 et devait produire un avancement crédible rapidement.

## Décision
Adopter une architecture microservices : services métier petits, indépendants, conteneurisés, exposés via un gateway.

## Alternatives considérées
| Alternative | Avantage | Inconvénient | Raison du rejet |
|---|---|---|---|
| Monolithe modulaire | Simple, rapide, moins d’ops | Ne répond pas directement au sujet | Non aligné avec l’objectif pédagogique |
| SOA/lourd | Standard entreprise | Trop complexe pour MVP/équipe réduite | Surcoût injustifié |

## Conséquences
- **Positives** : séparation des responsabilités, déploiement indépendant, alignement cloud-native.
- **Négatives** : complexité réseau, observabilité, cohérence distribuée, administration plus riche.
- **Risques** : sur-découpage prématuré. Mitigation : commencer par 2 services métier + gateway.

## Validation
- MVP P0 : `user-service`, `task-service`, `api-gateway` déployables via Docker Compose.
- Cible : 5 services métier + gateway (ADR-017).

## Liens
- ADR-002, ADR-004, ADR-006, ADR-008.
