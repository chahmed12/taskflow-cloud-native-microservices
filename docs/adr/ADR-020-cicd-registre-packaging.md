# ADR-020 — CI/CD, registre d’images et packaging déploiement
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P6

## Contexte
Le déploiement manuel ne passe pas à l’échelle et contredit l’administrabilité.

## Décision proposée
- GitHub Actions : lint, tests, build, scan Trivy, push GHCR.
- Tags SemVer + SHA.
- Packaging K8s via Kustomize (Helm si multi-environnement complexe).
- Déploiement automatisé vers environnement cible (staging puis prod/démo).

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Jenkins/GitLab CI | Viable, mais GitHub Actions simple si repo GitHub |
| Déploiement manuel | Non reproductible |
| Helm dès début | Utile, mais Kustomize suffit souvent au départ |

## Conséquences
- **Positives** : traçabilité, qualité, releases reproductibles.
- **Négatives** : maintenance pipeline, gestion secrets CI.

## Validation
- PR déclenche CI; merge main build/push image.
- Déploiement staging reproductible; rollback documenté.
