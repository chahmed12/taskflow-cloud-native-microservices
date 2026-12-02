# ADR-018 — Messaging async et événements métier
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P5

## Contexte
Notification et reporting ne doivent pas bloquer le flux CRUD principal. L’évolution multi-services nécessite du découplage.

## Décision proposée
Introduire RabbitMQ (MVP async) avec événements métier versionnés (`task.created`, `task.status.changed`, `project.member.added`). Utiliser outbox pattern côté producteurs critiques. Consommateurs idempotents.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Appels REST sync uniquement | Couplage temporel, latence, cascade d’échecs |
| Kafka | Puissant mais plus lourd à opérer pour ce périmètre |
| Redis Streams | Option viable, moins standard “broker métier” pédagogique |

## Conséquences
- **Positives** : découplage, résilience, extensibilité.
- **Négatives** : complexité opérationnelle, delivery at-least-once, idempotence obligatoire.

## Validation
- Événement publié une fois métier, consommé idempotent.
- Message dupliqué ne crée pas de double notification/KPI.
- DLQ/monitoring des files en P8.
