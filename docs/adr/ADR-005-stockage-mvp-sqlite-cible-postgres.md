# ADR-005 — SQLite en MVP, PostgreSQL en cible
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0/P2

## Contexte
Le P0 devait être livrable rapidement sur une machine locale avec contraintes de temps.

## Décision
- **MVP** : SQLite par service, fichier dans volume Docker, zéro infra DB externe.
- **Cible** : PostgreSQL par service avec migrations Alembic, backup/restore, credentials gérés.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Postgres immédiat | Plus réaliste, mais plus de setup pour P0 |
| In-memory | Perte données au redémarrage, peu crédible |
| MongoDB | Pas nécessaire pour domaine relationnel simple |

## Conséquences
- **Positives** : démo P0 rapide.
- **Négatives** : SQLite non adapté multi-réplicas/prod ; migration à planifier.
- **Mitigation** : ADR-014, abstraction accès données, tests migration.

## Validation
- P0 : persistance via volumes Docker.
- P2 : migration Postgres, `docker compose down/up` conserve données, restore testé.
