# Administration — Décisions et runbook MVP

## 1. Objectif
Définir les décisions d’administration nécessaires pour exploiter l’avancement MVP : déploiement, configuration, supervision, logs, sauvegarde, sécurité minimale et exploitation.

## 2. Décisions d’administration

| ID | Domaine | Décision | Implémentation MVP | Cible production | Risque si ignoré | État |
|---|---|---|---|---|---|---|
| ADM-01 | Déploiement | Déploiement déclaratif reproductible | `docker-compose.yml`, `docker compose up --build -d` | CI/CD + GitOps/K8s | Déploiements manuels non reproductibles | MVP |
| ADM-02 | Configuration | Externaliser la config | Variables d’environnement, `.env.example` | ConfigMaps/Secrets/Vault | Secrets dans le code, dérive d’env | MVP |
| ADM-03 | Secrets | Aucun secret réel commité | `.env.example` seulement, `.env` ignoré | Secret Manager/K8s Secrets chiffrés | Fuite de credentials | MVP |
| ADM-04 | Supervision | Health checks par composant | `/health` + `healthcheck` Docker + probes K8s draft | Prometheus/Grafana/alerting | Pannes non détectées | MVP |
| ADM-05 | Logs | Centraliser via stdout au départ | Logs applicatifs stdout/stderr, `docker compose logs` | Loki/ELK + corrélation request-id | Diagnostic lent | MVP |
| ADM-06 | Disponibilité | Services stateless | État en DB/volume, conteneurs remplaçables | Réplicas, HPA, rolling updates | Indisponibilité lors incident | Partiel |
| ADM-07 | Sauvegarde/reprise | Persistance et procédure documentée | Volumes Docker, commandes backup/restore SQLite | Backups automatisés PostgreSQL, tests restore | Perte de données | Documenté |
| ADM-08 | Sécurité réseau | Exposition minimale | Seul gateway publie `8080`; services sur réseau interne | TLS, WAF/rate-limit, mTLS/service mesh | Surface d’attaque élevée | MVP |
| ADM-09 | Contrôle d’accès | Auth hors périmètre MVP, mais prévue | Pas d’auth implémentée, endpoint internes non exposés | OIDC/JWT, RBAC admin | Accès non autorisé | Roadmap |
| ADM-10 | Exploitation | Runbook opérateur | Procédures démarrage/vérification/incident | Playbooks on-call, SLO/SLA | Dépendance à une personne | MVP |
| ADM-11 | Changements | Traçabilité des décisions | Docs ADR/admin + Git | PR, revue, changelog, versioning API | Régressions non maîtrisées | MVP |
| ADM-12 | Livraison | Pipeline CI minimal prévu | Workflow CI draft en roadmap | Build/test/scan/push/deploy automatisés | Erreurs humaines en livraison | Roadmap |

## 3. Runbook d’exploitation

### 3.1 Démarrage
```powershell
cd C:\Users\MLAB\cloud-native-microservices-avancement
docker compose up --build -d
docker compose ps
```
Critère de succès : tous les services sont `running` ou `healthy`.

### 3.2 Vérification santé
```powershell
curl http://localhost:8080/health
curl http://localhost:8080/users/health
curl http://localhost:8080/tasks/health
```
Réponse attendue : JSON avec `status: ok`.

### 3.3 Vérification fonctionnelle
```powershell
curl -X POST http://localhost:8080/users/users -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com"}'
curl http://localhost:8080/tasks/tasks -H "Content-Type: application/json" -d '{"title":"Préparer démo","owner_id":1}'
curl http://localhost:8080/users/users
curl http://localhost:8080/tasks/tasks
```

### 3.4 Consultation logs
```powershell
docker compose logs --tail=100
docker compose logs -f user-service
docker compose logs -f task-service
docker compose logs -f api-gateway
```

### 3.5 Redémarrage d’un service
```powershell
docker compose restart user-service
docker compose restart task-service
docker compose restart api-gateway
```

### 3.6 Arrêt
```powershell
docker compose down
```

## 4. Sauvegarde et restauration (MVP SQLite)

### Sauvegarde
```powershell
docker run --rm -v cloud-native-microservices-avancement_user-data:/data -v ${PWD}:/backup alpine sh -c "cp /data/user.db /backup/user.db.bak"
docker run --rm -v cloud-native-microservices-avancement_task-data:/data -v ${PWD}:/backup alpine sh -c "cp /data/task.db /backup/task.db.bak"
```

### Restauration
```powershell
docker compose down
docker run --rm -v cloud-native-microservices-avancement_user-data:/data -v ${PWD}:/backup alpine sh -c "cp /backup/user.db.bak /data/user.db"
docker run --rm -v cloud-native-microservices-avancement_task-data:/data -v ${PWD}:/backup alpine sh -c "cp /backup/task.db.bak /data/task.db"
docker compose up -d
```
> Note : noms des volumes à adapter selon `docker volume ls`. En production, utiliser PostgreSQL avec sauvegardes automatisées et tests de restauration.

## 5. Gestion des incidents (MVP)

| Symptôme | Vérification | Action |
|---|---|---|
| Gateway 502 | `docker compose ps`, logs gateway/service | Redémarrer service cible, vérifier port/réseau |
| Service unhealthy | `docker compose logs <service>` | Vérifier erreur démarrage, variable env, DB path |
| Données absentes | vérifier volume, requêtes POST | Vérifier volume non supprimé, restaurer backup |
| Port 8080 occupé | `Get-NetTCPConnection -LocalPort 8080` | Modifier `GATEWAY_PORT` dans `.env` |
| Build échoue | logs build Docker | Vérifier Docker Desktop, dépendances, réseau |

## 6. Checklist avant démo
- [ ] Docker Desktop démarré.
- [ ] `docker compose up --build -d` exécuté.
- [ ] `/health` gateway et services OK.
- [ ] Scénario CRUD exécuté via gateway.
- [ ] Captures ou terminal prêt.
- [ ] Limites MVP assumées dans les slides.