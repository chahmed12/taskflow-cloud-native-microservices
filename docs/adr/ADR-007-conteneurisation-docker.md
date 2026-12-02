# ADR-007 — Conteneurisation Docker par service
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0

## Contexte
Le projet doit être cloud-native, reproductible et portable.

## Décision
Chaque service a un Dockerfile. Les images sont buildées localement puis publiées en registre (GHCR) en cible CI/CD.

## Alternatives considérées
| Alternative | Raison du rejet |
|---|---|
| Exécution locale sans conteneur | “Marche chez moi”, non reproductible |
| VM par service | Lourd, lent, peu cloud-native |

## Conséquences
- **Positives** : parité environnement, packaging standard, base K8s.
- **Négatives** : gestion images, sécurité supply chain, taille build.
- **Mitigation** : images slim, `.dockerignore`, scan Trivy, tags SemVer.

## Validation
- P0 : build images user/task.
- P6 : images taguées et poussées au registre.
