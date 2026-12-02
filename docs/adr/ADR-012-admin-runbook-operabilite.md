# ADR-012 — Administrabilité par runbooks et healthchecks
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0

## Contexte
Le sujet demande explicitement des décisions d’administration. Un service non opérable n’est pas administrable.

## Décision
Chaque composant expose un healthcheck. Un runbook documente démarrage, vérification, logs, incidents courants, backup/restore, arrêt.

## Alternatives considérées
| Alternative | Raison du rejet |
|---|---|
| Documentation implicite/orale | Non reproductible, dépend d’une personne |
| Automatisation totale immédiate | Souhaitable, mais runbook reste nécessaire |

## Conséquences
- **Positives** : exploitation reproductible, démo plus robuste.
- **Négatives** : maintenance documentaire.
- **Mitigation** : mettre à jour runbook à chaque changement d’infra.

## Validation
- `docs/administration.md` et checklist démo présents.
- Procédures smoke test exécutables.
