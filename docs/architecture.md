# Architecture — Décisions et avancement

## 1. Contexte
Projet : déployer et administrer un service/application cloud-native basé sur une architecture microservices.  
État avant intervention : **0 avancement** (aucun artefact technique vérifiable).  
État visé pour la présentation : **avancement Sprint 0→1** avec décisions structurantes, MVP local déployable et roadmap.

## 2. Périmètre MVP
### Inclus
- 2 microservices métier indépendants : `user-service`, `task-service`.
- API Gateway comme point d’entrée unique.
- Communication REST/JSON synchrone.
- Conteneurisation Docker + orchestration locale Docker Compose.
- Health checks, configuration par variables d’environnement, logs stdout.
- Manifests Kubernetes draft pour la cible cloud-native.

### Exclu (roadmap)
- AuthN/AuthZ complète (OAuth2/JWT), TLS bout en bout.
- Base PostgreSQL managée par service en environnement déployé.
- Observabilité complète (metrics, tracing, alerting).
- CI/CD complet, déploiement cloud, autoscaling production.

## 3. Diagramme d’architecture

```mermaid
flowchart LR
    C[Client / Postman / Browser] --> G[API Gateway\nNginx :8080]

    subgraph Docker Network: microservices-net
        G -->|/users/*| U[user-service\nFastAPI :8001]
        G -->|/tasks/*| T[task-service\nFastAPI :8002]
        U --> UDB[(SQLite volume\nuser-data)]
        T --> TDB[(SQLite volume\ntask-data)]
    end

    subgraph Administration
        HC[Health checks\n/health]
        LOG[Logs stdout/stderr\ndocker compose logs]
        ENV[Config env\n.env.example]
    end

    HC -.-> U
    HC -.-> T
    HC -.-> G
```

## 4. Flux principaux
1. **Création utilisateur** : Client → Gateway `/users/users` → `user-service` → SQLite user.
2. **Création tâche** : Client → Gateway `/tasks/tasks` → `task-service` → SQLite task.
3. **Supervision** : Admin → `/health` sur gateway/services → statut `ok`.
4. **Diagnostic** : Admin → `docker compose logs -f <service>` → analyse incident.

## 5. Décisions d’architecture (ADR résumé)

| ID | Décision | Option retenue | Alternatives considérées | Justification | Conséquences | État |
|---|---|---|---|---|---|---|
| ADR-A1 | Style architectural | Microservices | Monolithe modulaire | Répond directement au sujet et permet séparation des responsabilités | Plus de complexité opérationnelle | Accepté |
| ADR-A2 | Découpage | `user-service`, `task-service` par domaine | 1 service unique | Services petits, déployables et évolutifs indépendamment | Nécessite gateway et conventions API | Accepté |
| ADR-A3 | Protocole inter-service/client | REST HTTP/JSON | gRPC, messaging async | Simple, lisible, compatible curl/Postman, rapide à livrer | Moins efficace que gRPC pour gros volumes | Accepté MVP |
| ADR-A4 | Données | Database-per-service (logique) | Base partagée | Évite couplage par schéma et facilite autonomie | Transactions distribuées plus complexes plus tard | Accepté |
| ADR-A5 | Stockage MVP | SQLite par service en volume | PostgreSQL immédiat | Zéro dépendance infra pour démo rapide | Non adapté production multi-instance | Accepté MVP |
| ADR-A6 | Point d’entrée | API Gateway Nginx | Appels directs aux services | Point unique, routage, futur auth/rate-limit/TLS | Composant supplémentaire à administrer | Accepté |
| ADR-A7 | Packaging | Dockerfile par service | Exécution locale sans conteneur | Reproductibilité, parité env, base cloud-native | Temps build initial | Accepté |
| ADR-A8 | Orchestration locale | Docker Compose | K8s local obligatoire | Lancement rapide pour avancement | Moins proche prod que K8s | Accepté MVP |
| ADR-A9 | Orchestration cible | Kubernetes manifests | Docker Compose uniquement | Standard cloud-native, scaling, self-healing, déclaratif | Complexité d’exploitation | Draft |
| ADR-A10 | Configuration | Variables d’environnement | Hardcodage/config dans image | 12-factor, séparation code/config | Discipline de gestion secrets requise | Accepté |
| ADR-A11 | Observabilité minimale | `/health` + logs stdout | Aucune observabilité | Nécessaire pour administration et démo | Insuffisant pour production | Accepté MVP |
| ADR-A12 | Sécurité MVP | Gateway exposé, services internes réseau Docker | Tout exposé | Réduit surface d’exposition | Pas de contrôle d’accès fin | Accepté MVP |

## 6. Modèle de données MVP

### user-service
```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com",
  "created_at": "2026-05-21T10:00:00Z"
}
```

### task-service
```json
{
  "id": 1,
  "title": "Préparer démo",
  "owner_id": 1,
  "status": "todo",
  "created_at": "2026-05-21T10:05:00Z"
}
```

## 7. Contrats API MVP

| Service | Méthode | Route | Description |
|---|---|---|---|
| gateway | GET | `/health` | Santé gateway |
| user-service | GET | `/health` | Santé service |
| user-service | GET | `/users` | Liste utilisateurs |
| user-service | POST | `/users` | Crée utilisateur |
| task-service | GET | `/health` | Santé service |
| task-service | GET | `/tasks` | Liste tâches |
| task-service | POST | `/tasks` | Crée tâche |

## 8. Évolution cible (post-MVP)
- Remplacer SQLite par PostgreSQL par service.
- Ajouter auth JWT/OIDC au gateway.
- Ajouter OpenTelemetry + Prometheus + Grafana + Loki.
- Ajouter CI/CD : lint, tests, build image, scan vulnérabilités, déploiement K8s.
- Ajouter contrats OpenAPI et tests d’intégration end-to-end.