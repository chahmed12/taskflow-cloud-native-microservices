# ADR-022 — Observabilité production, alerting et SLO
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P8

## Contexte
Une plateforme administrée doit permettre de détecter, diagnostiquer et corriger les incidents.

## Décision proposée
- **Metrics** : Prometheus + instrumentation services/gateway.
- **Dashboards** : Grafana.
- **Logs** : Loki (ou ELK selon contrainte), logs JSON avec request-id.
- **Alerting** : Alertmanager (service down, 5xx, latence élevée, file broker saturée).
- **SLO initiaux** : disponibilité gateway/API, taux d’erreur, latence p95.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Logs seuls | Diagnostic incomplet |
| SaaS observabilité | Bien, mais dépend budget/cible |
| OpenTelemetry full dès départ | Excellent, mais prioriser fondations |

## Conséquences
- **Positives** : exploitation proactive, meilleure soutenance/admin.
- **Négatives** : coût infra, configuration, bruit d’alertes.

## Validation
- Dashboard par service et global.
- Alerte déclenchée lors d’arrêt simulé.
- Runbook d’incident référencé par alerte.
