# Index des alertes quotidiennes TR_opti

Période auditée : **20–27 décembre 2026**. Marchés attendus dans chaque alerte : crypto et actions US.

## État de traçabilité

| Date | Archive | Couverture du contenu | Crypto | Actions US |
|---|---|---|---|---|
| 20/12 | [Archive](2026-12-20.md) | Partielle ; 3 exécutions confirmées, sorties exactes pas toutes disponibles | Proposition compression 5m + breakout / filtre 1h documentée dans une fiche séparée | Sortie spécifique non récupérable |
| 21/12 | [Archive](2026-12-21.md) | Métadonnées + contexte partiel | Contenu exact non récupérable | Contenu exact non récupérable |
| 22/12 | [Archive](2026-12-22.md) | Décision partielle | « Aucune nouvelle piste suffisamment justifiée » rapporté dans le contexte | Recherche d'une piste distincte mentionnée, détails non récupérables |
| 23/12 | [Archive](2026-12-23.md) | Partielle | Contenu exact non récupérable | Protocole d'ablation ORB proposé, non exécuté |
| 24/12 | [Archive](2026-12-24.md) | Reconstruction partielle des deux pistes et limites conservées dans le contexte | Rendement retardé / même heure, NEEDS_MORE_EVIDENCE | Réversion post-gap nocturne, NEEDS_MORE_EVIDENCE |
| 25/12 | [Archive](2026-12-25.md) | Métadonnées seulement | Contenu exact non récupérable | Contenu exact non récupérable |
| 26/12 | [Archive](2026-12-26.md) | Métadonnées seulement | Contenu exact non récupérable | Contenu exact non récupérable |
| 27/12 | [Archive](2026-12-27.md) | Résultat conservé, résumé structuré ; sortie historique partiellement tronquée lors de la récupération | Ablation EMA déjà documentée (doublon) | Réversion overnight-to-intraday, NEEDS_MORE_EVIDENCE |

## Exécutions confirmées par l'automatisation

Les horaires ci-dessous sont ceux des métadonnées du système. UTC est indiqué pour éviter toute ambiguïté ; en décembre, l'heure de Paris est UTC+1.

| Date | Run ID | Début UTC | Fin UTC |
|---|---|---:|---:|
| 20/12 | `904243b0-026c-832a-b60d-a91c88936409` | 08:04:50 | 08:05:28 |
| 20/12, extra | `fe473580-d9b0-8323-a54e-8452f27beb57` | 12:31:20 | 12:31:50 |
| 20/12, extra | `6fa18824-efe8-8332-a2d7-99990f67402a` | 12:51:06 | 12:51:32 |
| 21/12 | `495f7bf0-0310-8330-a584-967d4f1a5b70` | 08:10:25 | 08:10:45 |
| 22/12 | `2ea0f8ea-285c-8322-a4eb-767e82790670` | 08:02:58 | 08:03:21 |
| 23/12 | `53e7e5ad-90b0-8328-b138-1f69b6cb1067` | 08:03:25 | 08:03:51 |
| 24/12 | `f84a6844-5904-832e-ae50-8f0322483193` | 08:01:37 | 08:02:12 |
| 25/12 | `fc56bf07-2c4c-8320-a3f6-07bf08768acf` | 08:03:59 | 08:04:51 |
| 26/12 | `af430516-a770-8326-bf86-f1939817e1ef` | 07:55:43 | 07:56:15 |
| 27/12 | `a9686ebb-05d4-832c-ae52-1d59966e127a` | 07:56:46 | 07:57:44 |

## Limitation de récupération

Les métadonnées prouvent qu'un run est terminé, mais le mécanisme d'historique disponible expose le contenu détaillé du dernier résultat seulement ; le corps complet de chaque ancien run n'a pas pu être récupéré par cet outil. Les pages indiquées comme partielles rendent donc ce trou documentaire explicite et ne prétendent pas reproduire le texte original. Les pistes connues sont distinguées des éléments inconnus : aucune règle non récupérée n'est inventée.

## Règle à appliquer pour les prochaines alertes

Chaque exécution doit écrire une archive datée, mettre à jour les deux registres et ajouter le lien dans la synthèse, y compris si l'issue est « aucun candidat », « doublon » ou « preuves insuffisantes ». Les fiches de propositions sont créées seulement pour un candidat réellement distinct. Aucun backtest ou changement du moteur n'est autorisé par cette règle de documentation.
