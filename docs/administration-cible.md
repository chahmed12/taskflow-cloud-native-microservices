# Administration cible — TaskFlow

## 1. Objectif
Définir l’administration cible pour exploiter TaskFlow en cloud-native : déploiement, configuration, sécurité, observabilité, continuité, exploitation.

## 2. Matrice de décisions d’administration

| ID | Domaine | MVP actuel | Cible finale | Contrôles / Artefacts | Phase |
|---|---|---|---|---|---|
| ADM-01 | Déploiement | Docker Compose local | K8s + CI/CD GitOps/light | manifests Kustomize, pipeline | P6-P7 |
| ADM-02 | Configuration | `.env.example` | ConfigMaps + Secrets/SOPS | templates, revue PR | P1-P7 |
| ADM-03 | Secrets | aucun secret commité | Secret Manager/K8s Secrets chiffrés, rotation | `.gitignore`, scan secrets | P3+ |
| ADM-04 | Identité & accès | non implémenté | JWT/OIDC, RBAC, least privilege | policies gateway, matrice rôles | P3 |
| ADM-05 | Supervision | `/health` | liveness/readiness/startup, Prometheus, alertes | probes, dashboards, alert rules | P1-P8 |
| ADM-06 | Logs | stdout docker logs | logs JSON centralisés, request-id, rétention | Loki/ELK, conventions logs | P1-P8 |
| ADM-07 | Sauvegarde/DR | backup SQLite manuel | backups Postgres automatisés, RPO/RTO, test restore | cronjobs/jobs, runbook DR | P2-P7 |
| ADM-08 | Réseau/sécurité | gateway seul exposé | TLS, Ingress, NetworkPolicies, rate limit | cert-manager, policies | P3-P7 |
| ADM-09 | Disponibilité | restart unless-stopped | replicas, rolling update, HPA, PDB | K8s resources, SLO | P7-P8 |
| ADM-10 | Livraison | manuel | CI lint/test/build/scan/push/deploy | GitHub Actions, GHCR | P6 |
| ADM-11 | Observabilité métier | aucune | KPIs reporting, alertes métier/tech | dashboards Grafana | P5-P8 |
| ADM-12 | Exploitation | runbook MVP | runbooks deploy/incident/rollback/DR | `docs/runbooks/*` | continu |
| ADM-13 | Gestion incidents | table simple | on-call léger, severités, postmortem court | templates incident | P8 |
| ADM-14 | Conformité/hygiène | docs ADR/ADM | traçabilité décisions, audit config, scans | ADR, SBOM/scan, changelog | continu |

## 3. Runbooks minimum à produire
- `runbooks/deploy-local.md` — Compose, smoke test.
- `runbooks/deploy-k8s.md` — apply, rollout, rollback.
- `runbooks/incident-service-down.md` — diagnostic, mitigation.
- `runbooks/backup-restore-postgres.md` — backup, restore, vérification.
- `runbooks/secrets-rotation.md` — rotation JWT/DB/registry.

## 4. SLO initiaux (cible)

| SLI | SLO cible | Mesure |
|---|---:|---|
| Disponibilité gateway/API | 99% (démo/projet) | up probe / HTTP success |
| Taux erreurs 5xx | < 2% | métriques HTTP |
| Latence p95 API CRUD | < 500ms (local/kind) | histogramme requêtes |
| Succès déploiement | > 95% | CI/CD pipeline |

## 5. Checklist d’administration finale
- [ ] Aucun secret dans Git.
- [ ] Tous les services ont liveness/readiness.
- [ ] Dashboards et alertes testés.
- [ ] Backup/restore PostgreSQL testé.
- [ ] Déploiement et rollback K8s testés.
- [ ] Pipeline CI/CD vert.
- [ ] Runbooks accessibles et à jour.
