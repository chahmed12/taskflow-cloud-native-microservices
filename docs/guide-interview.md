# Guide d’entretien — TaskFlow

> Document de préparation à la soutenance/entretien : définitions, questions logiques, questions techniques, mises en situation, réponses courtes formulables à l’oral.
> Références : `README.md`, `docs/but-final.md`, `docs/plan-projet.md`, `docs/architecture.md`, `docs/administration.md`, `docs/administration-cible.md`, `docs/adr/*`.

---

## 1. Pitch projet (30 secondes)

> **Q. Présente ton projet en 30 secondes.**
>
> **R.** TaskFlow est une application cloud-native de gestion de projets et de tâches, construite en microservices. Le MVP Sprint 0→1 comprend deux services métier (`user-service`, `task-service`) derrière une API Gateway Nginx, déployés localement via Docker Compose, avec health checks, configuration externalisée et manifests Kubernetes draft. La cible est de passer à 5 microservices métier avec PostgreSQL par service, auth JWT, communication événementielle, CI/CD et observabilité.

> **Q. Quelle est la différence entre ce qui est fait et ce qui est visé ?**
>
> **R.** Le fait : 2 services + gateway, Compose, K8s draft, docs ADR/administration, smoke test. Le visé : `identity-service`, `project-service`, `notification-service`, `reporting-service`, PostgreSQL, RabbitMQ, auth, CI/CD, déploiement K8s validé et observabilité. Je ne présente pas la cible comme déjà livrée.

> **Q. Qu’as-tu fait personnellement ?**
>
> **R.** J’ai produit l’architecture et les ADR, implémenté les endpoints FastAPI et la persistance, configuré la gateway et Docker Compose, rédigé les runbooks d’administration et préparé la roadmap de généralisation.

---

## 2. Définitions clés

### 2.1 Architecture

> **Q. Cloud-native, c’est quoi ?**
>
> **R.** Une approche de conception d’applications pensées pour le cloud : conteneurs, orchestration (Kubernetes), services découplés, configuration externe, scalabilité horizontale, observabilité et automatisation CI/CD.

> **Q. Microservices, c’est quoi ?**
>
> **R.** Un style architectural où l’application est découpée en services autonomes, chacun responsable d’un domaine métier, avec ses propres données, déployable et scalable indépendamment, communiquant par API ou événements.

> **Q. Bounded context, c’est quoi ?**
>
> **R.** Une frontière métier à l’intérieur de laquelle un terme a un sens précis. `user` (identité/propriétaire) et `task` (travail à suivre) sont deux bounded contexts : chacun a son modèle et ses règles.

> **Q. API Gateway, c’est quoi ?**
>
> **R.** Un point d’entrée unique qui reçoit les requêtes clients et les route vers les bons services internes. Il centralise aussi l’authentification, le rate limiting, le CORS, le TLS et l’observabilité (`gateway/nginx.conf`).

> **Q. Monolithe modulaire, c’est quoi ?**
>
> **R.** Une application unique, mais organisée en modules internes avec des frontières claires. Plus simple à déployer qu’un microservices, mais les modules ne se déploient pas indépendamment.

> **Q. 12-factor app, c’est quoi ?**
>
> **R.** Un ensemble de bonnes pratiques pour les applications cloud : configuration dans l’environnement, processus sans état, logs sur stdout, builds reproductibles, séparation build/release/run.

### 2.2 Conteneurs et orchestration

> **Q. Différence entre image et conteneur ?**
>
> **R.** L’image est un modèle immuable (code + dépendances). Le conteneur est une instance en exécution de cette image. On construit une image une fois, on lance plusieurs conteneurs.

> **Q. Docker Compose, c’est quoi ?**
>
> **R.** Un outil pour décrire et lancer plusieurs conteneurs sur une machine locale : réseau, volumes, variables d’environnement, dépendances et health checks. C’est notre orchestration locale MVP.

> **Q. Kubernetes, c’est quoi ?**
>
> **R.** Un orchestrateur de conteneurs pour un cluster : il gère le déploiement, le scaling, le self-healing, le réseau et la configuration déclarative. C’est notre cible cloud-native.

> **Q. Pod, Deployment, Service, c’est quoi ?**
>
> **R.** Le Pod est la plus petite unité d’exécution (un ou plusieurs conteneurs). Le Deployment gère les réplicas et les mises à jour des Pods. Le Service expose un ensemble de Pods avec une adresse stable.

> **Q. ConfigMap vs Secret ?**
>
> **R.** ConfigMap stocke de la configuration non sensible ; Secret stocke des données sensibles (mots de passe, clés). Un Secret doit être chiffré/restreint, jamais commité dans Git.

> **Q. Liveness, readiness, startup probe ?**
>
> **R.** Liveness redémarre un conteneur bloqué ; readiness décide s’il reçoit du trafic ; startup attend le démarrage initial. Elles évitent d’envoyer du trafic à un service pas prêt.

> **Q. Rolling update et rollback ?**
>
> **R.** Rolling update remplace progressivement les Pods sans coupure. Rollback revient à la version précédente si la nouvelle release échoue (`kubectl rollout undo`).

> **Q. HPA, c’est quoi ?**
>
> **R.** Horizontal Pod Autoscaler : Kubernetes ajuste automatiquement le nombre de réplicas selon la charge (CPU, mémoire, métriques custom).

### 2.3 Données

> **Q. Database-per-service, c’est quoi ?**
>
> **R.** Chaque microservice possède sa propre base/schéma et est seul à y accéder. Cela évite le couplage par les données et permet des déploiements indépendants (ADR-004).

> **Q. Migration de base de données, c’est quoi ?**
>
> **R.** Un changement versionné, reproductible et réversible du schéma ou des données, appliqué par un outil (Alembic, Flyway) avec des opérations `up` et `down`. Cela garantit le même schéma partout.

> **Q. Transaction ACID, c’est quoi ?**
>
> **R.** Atomicité, Cohérence, Isolation, Durabilité : une transaction s’exécute entièrement ou pas du tout, laisse la base cohérente, isole les opérations concurrentes et persiste le résultat.

> **Q. Cohérence éventuelle (eventual consistency), c’est quoi ?**
>
> **R.** Les données finissent par être cohérentes entre services, mais pas instantanément. On accepte un délai de propagation en échange du découplage et de la disponibilité.

> **Q. Idempotence, c’est quoi ?**
>
> **R.** Rejouer la même opération produit le même résultat, sans effet de bord supplémentaire. Essentiel pour les retries et les consommateurs d’événements : un doublon ne doit pas créer deux notifications.

> **Q. Read model / CQRS léger, c’est quoi ?**
>
> **R.** On sépare le modèle d’écriture du modèle de lecture. `reporting-service` maintient un modèle de lecture optimisé pour les KPIs, alimenté par événements, sans requêter les bases métier.

### 2.4 Communication

> **Q. Sync vs async, c’est quoi ?**
>
> **R.** Sync : l’appelant attend la réponse (REST). Async : l’appelant publie un événement et continue (broker). Sync est simple mais couplé ; async découple mais ajoute de la complexité et de la cohérence éventuelle.

> **Q. Message broker, c’est quoi ?**
>
> **R.** Un intermédiaire qui transporte des messages entre producteurs et consommateurs (RabbitMQ, Kafka). Il permet le découplage temporel et la distribution d’événements.

> **Q. Outbox pattern, c’est quoi ?**
>
> **R.** On écrit l’événement dans une table `outbox` dans la même transaction que le changement métier, puis un processus le publie sur le broker. Cela évite de perdre un événement ou de publier sans commit.

> **Q. Saga, c’est quoi ?**
>
> **R.** Une transaction distribuée gérée par étapes avec compensations. Exemple : valider un transfert, écrire au ledger, confirmer ; en cas d’échec, exécuter une compensation inverse.

> **Q. DLQ, c’est quoi ?**
>
> **R.** Dead Letter Queue : file où atterrissent les messages non traitables après plusieurs échecs, pour analyse et rejeu contrôlé sans bloquer la file principale.

> **Q. Timeout, retry, circuit breaker ?**
>
> **R.** Timeout borne l’attente ; retry retente un nombre limité de fois ; circuit breaker coupe les appels vers une dépendance en panne pour éviter l’effet cascade. Ces mécanismes améliorent la résilience.

### 2.5 Sécurité

> **Q. JWT, c’est quoi ?**
>
> **R.** JSON Web Token : un jeton signé contenant des claims (identité, rôles, expiration). Le serveur vérifie la signature sans stocker de session ; adapté aux API stateless.

> **Q. OAuth2 / OIDC, c’est quoi ?**
>
> **R.** OAuth2 est un cadre d’autorisation (déléguer l’accès). OIDC ajoute l’authentification et l’identité par-dessus OAuth2 (ID token). Keycloak en est une implémentation.

> **Q. RBAC, c’est quoi ?**
>
> **R.** Role-Based Access Control : les permissions sont attachées à des rôles (USER, ADMIN), et l’utilisateur hérite des permissions de ses rôles.

> **Q. 401 vs 403 ?**
>
> **R.** 401 Unauthorized : identité absente/invalide (pas authentifié). 403 Forbidden : identité valide mais droits insuffisants (authentifié mais non autorisé).

> **Q. CORS / CSRF, c’est quoi ?**
>
> **R.** CORS contrôle quelles origines web peuvent appeler l’API. CSRF empêche qu’un site tiers déclenche une action authentifiée via le navigateur (cookie). Utile avec cookies HttpOnly.

> **Q. Rate limiting, c’est quoi ?**
>
> **R.** Limiter le nombre de requêtes par client/fenêtre de temps pour protéger le service contre les abus et la surcharge.

### 2.6 Opérations

> **Q. CI/CD, c’est quoi ?**
>
> **R.** CI (intégration continue) : lint, tests, build à chaque commit. CD (livraison/déploiement continu) : publication d’images et déploiement automatisé. Objectif : livrer vite et de façon reproductible.

> **Q. Observabilité, c’est quoi ?**
>
> **R.** Capacité à comprendre l’état interne du système via trois piliers : logs, métriques et traces. Elle permet de détecter, diagnostiquer et prévenir les incidents.

> **Q. Logs, métriques, traces ?**
>
> **R.** Logs : événements textuels ; métriques : valeurs numériques agrégées (latence, erreurs) ; traces : parcours d’une requête à travers les services. Prometheus/Grafana pour métriques, Loki/ELK pour logs, OpenTelemetry pour traces.

> **Q. SLI, SLO, SLA ?**
>
> **R.** SLI = indicateur mesuré (ex. taux d’erreur). SLO = objectif interne sur ce SLI (ex. 99%). SLA = engagement contractuel avec pénalités. On pilote par SLO.

> **Q. RPO / RTO ?**
>
> **R.** RPO : perte de données maximale acceptée (fenêtre de sauvegarde). RTO : durée maximale de reprise après incident. Ils guident la stratégie de backup/restore.

> **Q. Health check, c’est quoi ?**
>
> **R.** Un endpoint qui indique si le service est vivant et prêt. Utilisé par Docker/K8s et le gateway pour ne pas router vers une instance défaillante (`/health`).

> **Q. Rollback, c’est quoi ?**
>
> **R.** Revenir à la version précédente d’un déploiement après un échec. En K8s : `kubectl rollout undo`. Il faut l’avoir automatisé et testé.

---

## 3. Questions logiques (conception)

> **Q. Pourquoi des microservices plutôt qu’un monolithe ?**
>
> **R.** Pour répondre au sujet, séparer les responsabilités et permettre des déploiements/scalings indépendants. Le prix est la complexité réseau, l’observabilité et la cohérence distribuée. Pour un petit projet, un monolithe modulaire serait plus simple.

> **Q. Quand faut-il éviter les microservices ?**
>
> **R.** Quand l’équipe est petite, le domaine mal connu, les invariants transactionnels forts, ou quand on n’a pas encore d’infrastructure d’observabilité/CI-CD. On commence souvent par un monolithe modulaire.

> **Q. Pourquoi 2 services au MVP puis 5 en cible ?**
>
> **R.** Le MVP prouve le découpage et le déploiement sans sur-ingénierie. La cible ajoute la valeur métier réelle : identité, projets, notification et reporting (ADR-002, ADR-017).

> **Q. Comment décide-t-on de créer un service ?**
>
> **R.** Critères : bounded context cohérent, données propres, rythme d’évolution distinct, besoin de charge/disponibilité différent, techno justifiée, peu d’appels synchrones, invariants transactionnels maîtrisés.

> **Q. Pourquoi database-per-service et pas une base partagée ?**
>
> **R.** La base partagée couple les services par le schéma et empêche l’évolution indépendante. Database-per-service impose de passer par API/événements, au prix de la cohérence distribuée (ADR-004).

> **Q. Pourquoi SQLite en MVP et PostgreSQL en cible ?**
>
> **R.** SQLite élimine l’infra pour la démo initiale. PostgreSQL apporte concurrence, transactions robustes, sauvegardes et exploitation multi-réplicas, nécessaires à la cible (ADR-005, ADR-014).

> **Q. Pourquoi centraliser l’auth au gateway ?**
>
> **R.** Un seul point de contrôle : validation JWT, RBAC et rate limiting. Les services restent focalisés sur le métier. Risque : le gateway devient critique, d’où réplicas et surveillance (ADR-016).

> **Q. Validation synchrone ou événements pour `owner_id`/`project_id` ?**
>
> **R.** Au début, validation synchrone REST avec timeout pour garantir l’intégrité. Les événements viennent ensuite pour les projections/read models. C’est un compromis intégrité vs couplage (ADR-015).

> **Q. Comment gérer un événement dupliqué ?**
>
> **R.** Grâce à l’idempotence : clé d’événement unique, table de déduplication ou contrainte unique côté consommateur. Un doublon ne doit pas produire de double notification/KPI (ADR-018).

> **Q. Comment migrer sans coupure ?**
>
> **R.** Pattern expand/contract : ajouter le nouveau champ compatible, déployer, migrer les données, puis supprimer l’ancien champ. Les migrations doivent être réversibles et testées.

> **Q. Pourquoi un pattern outbox ?**
>
> **R.** Pour publier un événement de façon fiable : l’écriture métier et l’écriture de l’événement sont dans la même transaction. On évite les événements fantômes ou perdus.

> **Q. Comment scaler horizontalement ?**
>
> **R.** Services sans état, base adaptée, plusieurs réplicas derrière un service/load balancer. En K8s, HPA ajuste les réplicas selon la charge. Il faut identifier le goulot (DB, broker, I/O).

---

## 4. Questions techniques (par pile)

### 4.1 Docker / Docker Compose

> **Q. Quelle est la différence entre un volume et un bind mount ?**
>
> **R.** Le volume est géré par Docker (persistant, portable). Le bind mount monte un chemin de l’hôte (pratique en dev). En prod/K8s, on préfère volumes/PVC.

> **Q. À quoi sert `depends_on` avec `condition: service_healthy` ?**
>
> **R.** À attendre que le service dépendant soit healthy avant de démarrer. Sans health check, `depends_on` n’attend que le démarrage du conteneur, pas sa disponibilité réelle.

> **Q. Comment optimiser une image Docker ?**
>
> **R.** Image de base slim, `.dockerignore`, installer seulement les dépendances nécessaires, ordonner le cache (requirements avant code), utilisateur non-root, scan Trivy.

> **Q. Commande pour voir l’état et les logs ?**
>
> **R.** `docker compose ps` pour l’état, `docker compose logs -f <service>` pour les logs, `docker compose up --build -d` pour (re)lancer.

### 4.2 FastAPI / Pydantic

> **Q. Pourquoi FastAPI pour ce projet ?**
>
> **R.** Rapide à développer, validation Pydantic intégrée, génération OpenAPI automatique, async natif et adapté aux APIs REST du MVP.

> **Q. Comment valides-tu l’entrée ?**
>
> **R.** Avec des modèles Pydantic (`TaskCreate`) : types, longueurs minimales/maximales, valeurs autorisées (`Literal`). Les erreurs sont renvoyées automatiquement en 422, et les règles métier en 400 via `HTTPException`.

> **Q. Comment exposes-tu la santé ?**
>
> **R.** Un endpoint `/health` renvoie `status`, `service`, `timestamp` et `db_path`. Il est utilisé par Docker healthcheck, K8s probes et le gateway.

> **Q. Comment gères-tu les logs ?**
>
> **R.** Logging Python vers stdout/stderr avec niveau configurable (`LOG_LEVEL`). En cible, logs JSON, request-id et collecte Loki/ELK.

### 4.3 SQLite / PostgreSQL / migrations

> **Q. Pourquoi une migration et pas un `CREATE TABLE IF NOT EXISTS` ?**
>
> **R.** `CREATE TABLE IF NOT EXISTS` ne gère pas l’évolution (ajout de colonne, index, contrainte). Une migration versionnée garantit l’ordre, la reproductibilité et le rollback.

> **Q. Comment fonctionne une migration Alembic ?**
>
> **R.** Un fichier de révision contient `upgrade()` et `downgrade()`. `alembic upgrade head` applique les révisions en attente ; `alembic downgrade -1` annule la dernière.

> **Q. Comment sauvegardes-tu PostgreSQL ?**
>
> **R.** `pg_dump` pour un backup logique, restauration avec `psql`/`pg_restore`. Il faut automatiser, tester la restauration et définir RPO/RTO.

> **Q. SQLite est-il adapté à la production ?**
>
> **R.** Non pour un service multi-réplicas à forte concurrence. Il est adapté au MVP local/mono-instance ; la cible est PostgreSQL.

### 4.4 Nginx / API Gateway

> **Q. Comment routes-tu `/users/` vers le service ?**
>
> **R.** Un `location /users/` avec `proxy_pass http://user_service/`. Le slash final réécrit `/users/users` en `/users` côté service (`gateway/nginx.conf:36`).

> **Q. Comment ajoutes-tu l’auth au gateway ?**
>
> **R.** En cible, Nginx (ou lua/nginx) ou un gateway dédié valide le JWT, vérifie les rôles et injecte des headers de confiance vers les services internes. Une alternative est Traefik/Kong.

### 4.5 Kubernetes

> **Q. Explique un Deployment et un Service.**
>
> **R.** Le Deployment décrit l’image, les réplicas, les probes et la stratégie de mise à jour. Le Service donne une adresse réseau stable et répartit le trafic vers les Pods correspondant au sélecteur.

> **Q. Différence entre requests et limits ?**
>
> **R.** Requests = ressources garanties pour planifier le Pod. Limits = plafond maximal. Dépasser la limite mémoire peut entraîner un OOMKill.

> **Q. Comment configures-tu un service ?**
>
> **R.** Variables d’environnement issues de ConfigMap (non sensible) et Secret (sensible). Jamais de secret dans l’image ni dans Git.

> **Q. Comment déploies-tu et vérifies-tu ?**
>
> **R.** `kubectl apply -k` (Kustomize) ou `kubectl apply -f`, puis `kubectl rollout status deployment/<nom>` et `kubectl get pods,svc`.

### 4.6 RabbitMQ / événements

> **Q. Comment fonctionne RabbitMQ ?**
>
> **R.** Un producteur publie vers un exchange, qui route vers des queues selon une routing key. Les consommateurs lisent les queues. On configure retries et DLQ pour les échecs.

> **Q. At-least-once, at-most-once, exactly-once ?**
>
> **R.** At-most-once peut perdre ; at-least-once peut dupliquer ; exactly-once est difficile en distribué. On choisit souvent at-least-once + consommateurs idempotents.

> **Q. Comment garantis-tu qu’un événement n’est pas perdu ?**
>
> **R.** Outbox dans la transaction métier, accusés de réception broker, retries bornés et DLQ. On ne publie pas “à côté” de la transaction.

### 4.7 Sécurité

> **Q. Comment fonctionne un JWT ?**
>
> **R.** Trois parties : header, payload (claims), signature. Le serveur vérifie la signature et l’expiration. Pour RS256, la clé privée signe et la clé publique vérifie.

> **Q. Où stocker les secrets ?**
>
> **R.** Jamais dans Git ni dans l’image. En local : `.env` ignoré. En K8s : Secret chiffré/SOPS/SealedSecrets. En cloud : Secret Manager/Vault.

> **Q. Comment protéger un endpoint par rôle ?**
>
> **R.** Le token contient les rôles ; gateway/services vérifient le rôle requis. Exemple : `GET /reports` réservé à ADMIN, sinon 403.

### 4.8 CI/CD et observabilité

> **Q. Quelles étapes dans un pipeline CI/CD ?**
>
> **R.** Lint → tests unitaires/intégration → build image → scan vulnérabilités (Trivy) → push registry (GHCR) → déploiement staging → validation → prod. Chaque étape bloque si elle échoue.

> **Q. Comment monitore-t-on TaskFlow ?**
>
> **R.** Métriques Prometheus (latence, 5xx, up), dashboards Grafana, logs Loki, alertes Alertmanager. SLO initiaux : disponibilité, taux d’erreur, latence p95.

> **Q. Qu’est-ce qu’une alerte utile ?**
>
> **R.** Une alerte actionnable, liée à un SLI/SLO, avec un runbook. Trop d’alertes = fatigue ; on privilégie les symptômes utilisateurs.

---

## 5. Questions sur le projet

> **Q. Pourquoi `user` et `task` au départ ?**
>
> **R.** Deux bounded contexts clairs et une relation simple (`task.owner_id`), faciles à démontrer. C’est un choix de MVP, pas une obligation du sujet ; la cible ajoute project, notification et reporting.

> **Q. Quelles décisions d’architecture as-tu prises ?**
>
> **R.** Microservices, découpage par domaine, REST au MVP puis async, database-per-service, gateway, Docker/Compose, K8s cible, config externalisée, observabilité progressive, sécurité progressive (ADR-001 à 012).

> **Q. Quelles décisions d’administration as-tu prises ?**
>
> **R.** Déploiement déclaratif, config/secrets hors code, health checks, logs stdout, backup/restore, exposition minimale, runbooks, CI/CD et K8s cible (ADM-01 à 14 dans `docs/administration-cible.md`).

> **Q. Qu’est-ce qui ne marche pas encore ?**
>
> **R.** Pas d’auth, SQLite au lieu de PostgreSQL, pas de CI/CD ni d’observabilité complète, K8s non validé sur cluster, tests limités au smoke test. Ces limites sont assumées et planifiées.

> **Q. Comment as-tu vérifié le MVP ?**
>
> **R.** `py_compile` OK et `docker compose config` valide ; le smoke test (`scripts/smoke-test.ps1`) couvre health + CRUD via gateway. Le démarrage complet n’a pas été confirmé dans l’environnement de développement (timeout Docker), donc la validation finale est à exécuter localement.

> **Q. Quelle est la suite ?**
>
> **R.** P1 stabilisation (+ tests, `/api/v1`, OpenAPI), P2 PostgreSQL, P3 auth, P4 project-service, P5 async notification/reporting, P6 CI/CD, P7 K8s, P8 observabilité, P9 finalisation.

---

## 6. Mises en situation

> **Q. Le gateway renvoie 502. Que fais-tu ?**
>
> **R.** 1) `docker compose ps` pour l’état ; 2) logs gateway et service cible ; 3) vérifier le nom du service/réseau et le port ; 4) redémarrer le service ; 5) ajouter un health check si absent ; 6) prévenir par une alerte.

> **Q. Un service est unhealthy. Que fais-tu ?**
>
> **R.** Lire les logs du service, vérifier variables d’environnement et chemin DB, tester `/health` manuellement, vérifier les dépendances (DB/broker), corriger puis redémarrer. Documenter la cause.

> **Q. Une migration échoue en production. Que fais-tu ?**
>
> **R.** Arrêter le déploiement, restaurer le backup si nécessaire, exécuter le `downgrade` si réversible, corriger la migration, la tester sur une copie, puis redéployer. Ne jamais modifier une migration déjà appliquée.

> **Q. Un événement est traité deux fois. Que fais-tu ?**
>
> **R.** Vérifier l’idempotence du consommateur (clé unique/déduplication), corriger puis rejouer. À terme, ajouter une table de messages traités et une DLQ pour l’analyse.

> **Q. Un secret a fuité. Que fais-tu ?**
>
> **R.** Révoquer/rotation immédiate du secret, vérifier les logs d’accès, purger l’historique Git si commité, ajouter un scan de secrets en CI, et documenter l’incident.

> **Q. Pic de charge sur l’API. Que fais-tu ?**
>
> **R.** Vérifier les métriques (latence, erreurs, CPU), scaler les réplicas (HPA en K8s), ajouter du cache/rate limiting, identifier le goulot (DB, broker), puis optimiser.

> **Q. Une release est ratée. Que fais-tu ?**
>
> **R.** Déclencher le rollback (`kubectl rollout undo`), surveiller les SLI, communiquer, puis analyser la cause (postmortem court) et corriger en CI.

> **Q. Le port 8080 est occupé. Que fais-tu ?**
>
> **R.** `Get-NetTCPConnection -LocalPort 8080` pour identifier le processus, l’arrêter ou changer `GATEWAY_PORT` dans `.env`, puis relancer Compose.

---

## 7. Erreurs à éviter

> **Q. Quelles phrases ne pas dire en entretien ?**
>
> **R.** « Ça marche sur ma machine », « Je n’ai pas testé », « SQLite c’est bon pour la prod », « C’est fini » alors que la cible n’est pas livrée, ou inventer un historique de 2 semaines. Dire l’état réel et la roadmap est plus crédible.

> **Q. Quel piège classique en microservices ?**
>
> **R.** Le monolithe distribué : des services qui s’appellent constamment et partagent des règles. Si deux services sont inséparables, il faut les fusionner et documenter la décision.

---

## 8. Checklist et commandes à mémoriser

### Checklist avant entretien
- [ ] Savoir expliquer le pitch en 30 s.
- [ ] Savoir justifier chaque ADR majeur (001–022).
- [ ] Savoir expliquer ce qui est fait vs planifié.
- [ ] Savoir faire une démo smoke test.
- [ ] Savoir répondre aux mises en situation ci-dessus.
- [ ] Avoir les commandes clés en tête.

### Commandes utiles
```powershell
# Local
docker compose up --build -d
docker compose ps
docker compose logs -f task-service
.\scripts\smoke-test.ps1
docker compose down

# API
curl http://localhost:8080/health
curl http://localhost:8080/tasks/health
curl -X POST http://localhost:8080/tasks/tasks -H "Content-Type: application/json" -d '{"title":"Demo","owner_id":1}'

# Kubernetes
kubectl get pods,svc
kubectl describe pod <pod>
kubectl rollout status deployment/task-service
kubectl rollout undo deployment/task-service

# Migrations (cible)
alembic upgrade head
alembic downgrade -1

# Git
git status
git add -A
git commit -m "message"
git push -u origin main
```

---

## Références du projet
- `README.md` — démarrage et structure.
- `docs/but-final.md` — vision et Definition of Done.
- `docs/plan-projet.md` — roadmap P0–P9.
- `docs/architecture.md` — architecture MVP et ADR résumés.
- `docs/administration.md` / `docs/administration-cible.md` — décisions et runbooks.
- `docs/adr/README.md` — index des 22 ADR.
- `docs/TaskFlow-ADR-Plan.pdf` — version PDF consolidée.
