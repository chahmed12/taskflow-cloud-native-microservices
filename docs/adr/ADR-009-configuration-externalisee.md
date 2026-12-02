# ADR-009 — Configuration externalisée et secrets hors code
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0

## Contexte
Les microservices doivent s’exécuter dans plusieurs environnements sans changement de code.

## Décision
Toute config dépendante de l’environnement passe par variables d’environnement/ConfigMaps. Les secrets ne sont jamais commités ; `.env.example` documente les variables.

## Alternatives considérées
| Alternative | Raison du rejet |
|---|---|
| Hardcoder config | Non portable, risque fuite |
| Fichier secrets versionné | Fuite credentials |
| Vault immédiat | Trop lourd pour P0 |

## Conséquences
- **Positives** : 12-factor, portabilité, sécurité de base.
- **Négatives** : discipline d’exploitation nécessaire.
- **Mitigation** : `.gitignore`, K8s Secrets/SOPS en P3/P7, revue PR.

## Validation
- Aucun secret réel dans Git.
- Services configurables via env/ConfigMap.
