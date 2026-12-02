# ADR-010 — Observabilité minimale puis complète
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0/P8

## Contexte
Administrer sans visibilité rend le diagnostic et la démonstration fragiles.

## Décision
- **MVP** : endpoints `/health`, logs stdout/stderr, healthchecks Docker/K8s.
- **Cible** : Prometheus métriques, Grafana dashboards, Loki logs, Alertmanager, OpenTelemetry optionnel.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Aucune observabilité | Inacceptable pour administration |
| Stack complète P0 | Trop coûteux en temps |
| Observabilité managée cloud uniquement | Dépend de la cible cloud |

## Conséquences
- **Positives** : MVP administrable, trajectoire claire.
- **Négatives** : visibilité limitée avant P8.
- **Mitigation** : request-id logs en P1, métriques de base en P6/P8.

## Validation
- P0 : healthchecks et logs consultables.
- P8 : dashboard + alerte simulée + runbook.
