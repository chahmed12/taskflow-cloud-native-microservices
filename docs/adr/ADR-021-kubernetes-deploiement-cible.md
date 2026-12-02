# ADR-021 — Déploiement Kubernetes cible et stratégie de release
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P7

## Contexte
L’objectif cloud-native impose une orchestration cible. Docker Compose ne couvre pas scaling/self-healing/probes avancées.

## Décision proposée
- Déployer sur K8s (kind/minikube pour validation, cloud optionnel).
- Ressources : Namespace, Deployments, Services, ConfigMaps, Secrets, PVC, Ingress, HPA.
- Probes liveness/readiness, requests/limits, rolling updates, rollback.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Compose seul | Insuffisant pour cible cloud-native |
| VM + systemd | Pas aligné microservices/cloud-native |
| Managed PaaS sans K8s | Possible, mais K8s plus aligné sujet |

## Conséquences
- **Positives** : standard cloud-native, résilience, scalabilité.
- **Négatives** : complexité ops et debug.

## Validation
- Déploiement complet sur kind.
- `kubectl rollout status` OK; rollback testé.
- Services accessibles via Ingress/NodePort selon cible.
