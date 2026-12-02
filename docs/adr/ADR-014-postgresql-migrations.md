# ADR-014 — PostgreSQL par service et migrations
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P2

## Contexte
SQLite est adapté au MVP mais pas à la cible multi-réplicas/administration production-like.

## Décision proposée
Adopter PostgreSQL par service, avec migrations Alembic, comptes DB dédiés, backups et restore testés.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| SQLite conservé | Limites concurrence/réplication/ops |
| Postgres partagé multi-schemas | Risque de couplage, acceptable seulement transitoire |
| NoSQL par défaut | Inutile pour relations simples du domaine |

## Conséquences
- **Positives** : robustesse, transactions, outillage ops.
- **Négatives** : complexité infra, gestion credentials/migrations.

## Validation
- Migrations up/down appliquées en CI/dev.
- Données persistantes après redéploiement.
- Backup/restore testé et documenté.
