# AGENTS.md — Mémoire et consignes pour l’assistant

Ce fichier est la mémoire de travail de l’assistant sur ce projet. Il doit être lu avant toute réponse ou modification.

## Contexte projet
- **Projet** : TaskFlow — application cloud-native à base de microservices (gestion de projets/tâches).
- **Objectif** : démontrer l’architecture, le déploiement et l’administration en microservices ; préparer une soutenance/entretien.
- **État** : MVP Sprint 0→1 (`user-service`, `task-service`, `api-gateway`, Docker Compose, K8s draft, SQLite) + documentation ADR/plan.
- **Cible** : 5 microservices métier + gateway, PostgreSQL/service, auth, RabbitMQ, CI/CD, K8s, observabilité.

## Documents de référence
- `README.md`
- `docs/but-final.md`
- `docs/plan-projet.md`
- `docs/architecture.md`
- `docs/administration.md`
- `docs/administration-cible.md`
- `docs/avancement-detaille.md`
- `docs/adr/README.md` et `docs/adr/ADR-001` … `ADR-022`
- `docs/guide-interview.md`
- `docs/TaskFlow-ADR-Plan.pdf`

## Règles permanentes de réponse
1. **Toujours définir les notions** utilisées (cloud-native, microservices, gateway, idempotence, migration, outbox, SLO, etc.) dans un langage clair, avant de les employer.
2. **Toujours fournir des questions d’entretien avec leurs réponses** : pour chaque sujet, ajouter une ou plusieurs questions logiques/techniques et une réponse courte (2–6 lignes) formulable à l’oral.
3. **Distinguer clairement** : ce qui est **fait** (MVP actuel) / **draft** / **planifié** (roadmap). Ne jamais prétendre qu’une capacité non validée fonctionne.
4. **Répondre en français** par défaut, sauf demande contraire.
5. **Citer les fichiers** (`chemin:ligne`) et les ADR concernés quand on parle d’une décision.
6. **Transparence** : ne pas inventer d’historique de 2 semaines ; présenter un avancement honnête Sprint 0→1.
7. **Sécurité** : ne jamais exposer de secrets ; `.env` reste hors Git.
8. **Cohérence** : toute nouvelle décision structurante doit être ajoutée sous forme d’ADR ou de décision d’administration.

## Format des questions/réponses d’entretien
Utiliser ce format :

> **Q. <question>**  
> **R.** <réponse courte 2–6 lignes, avec exemple ou référence ADR si utile.>

## Commandes utiles
```powershell
docker compose up --build -d
docker compose ps
.\scripts\smoke-test.ps1
docker compose logs -f <service>
python scripts/generate_docs_pdf.py
```

## Rappel final
Chaque réponse doit être **définie**, **honnête sur l’état réel**, et **prête pour l’entretien**.
