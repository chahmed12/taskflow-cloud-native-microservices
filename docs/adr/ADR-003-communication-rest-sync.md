# ADR-003 — Communication REST/JSON synchrone
- **Statut** : Accepté
- **Date** : 2026-05-21
- **Phase** : P0

## Contexte
Le MVP doit être testable rapidement (curl/Postman/navigateur) et compréhensible en soutenance.

## Décision
Utiliser REST/HTTP JSON pour les communications client→gateway→services au MVP. Les appels inter-services synchrones sont limités et explicitement justifiés.

## Alternatives considérées
| Alternative | Avantage | Inconvénient | Décision |
|---|---|---|---|
| gRPC | Contrats forts, perf | Outillage/courbe apprentissage | Reporté |
| Messaging async uniquement | Découplage | Trop complexe pour CRUD MVP | Rejeté au P0 |
| REST + async events | Équilibré | Plus d’infra | Cible P5 (ADR-018) |

## Conséquences
- **Positives** : simplicité, debug facile, support outillage.
- **Négatives** : couplage temporel sur appels sync, moins efficace à grande charge.
- **Mitigation** : timeouts, retries bornés, circuit breaker en P8 ; async en P5.

## Validation
- Scénario démo via gateway avec requêtes HTTP.
- OpenAPI en P1.
