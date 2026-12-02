# ADR-016 — Authentification centralisée JWT/RBAC au gateway
- **Statut** : Proposé
- **Date** : 2026-05-21
- **Phase** : P3

## Contexte
La cible finale doit contrôler l’accès aux APIs. Le MVP n’a pas d’auth.

## Décision proposée
- `identity-service` émet les tokens (JWT MVP) et gère utilisateurs/rôles.
- Gateway valide JWT, applique RBAC basique et rate limiting.
- Services reçoivent identité validée via headers de confiance internes uniquement sur réseau privé.

## Alternatives considérées
| Alternative | Raison |
|---|---|
| Auth dans chaque service | Duplication logique, incohérences |
| OIDC/Keycloak immédiat | Très bon cible, mais plus lourd pour P3 |
| Pas d’auth | Non acceptable en cible |

## Conséquences
- **Positives** : contrôle centralisé, simplicité client.
- **Négatives** : gateway critique, gestion clés/tokens à administrer.

## Validation
- Sans token : 401. Rôle insuffisant : 403. Token valide : 200.
- Clés/secrets hors Git ; rotation documentée.
