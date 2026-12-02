# ADR-008 — Docker Compose MVP, Kubernetes cible
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0/P7

## Contexte
Il faut une démo locale rapide et une trajectoire cloud-native crédible.

## Décision
- **MVP** : Docker Compose pour dev/démo locale.
- **Cible** : Kubernetes (kind/minikube puis cloud optionnel) pour déploiement final.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| K8s dès P0 | Trop de friction pour premier avancement |
| Compose uniquement | Insuffisant pour objectif cloud-native/K8s |
| Docker Swarm/Nomad | Moins attendu dans le contexte pédagogique courant |

## Conséquences
- **Positives** : vitesse P0 + alignement cible.
- **Négatives** : double maintenance Compose/K8s.
- **Mitigation** : Kustomize/Helm, garder Compose simple, valider K8s en P7.

## Validation
- P0 : `docker compose up --build -d`.
- P7 : `kubectl apply`/Kustomize sur kind, rollout/rollback testés.
