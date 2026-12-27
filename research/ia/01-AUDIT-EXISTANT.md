# 01 — Audit de l'IA existante

Date : 28 décembre 2026  
Statut : audit documentaire ; aucune exécution modèle, aucun changement de configuration.

## 1. Le code est encore présent

### Analyste 4H

Le module [`scanner/ai_analyst.py`](../../scanner/ai_analyst.py) contient toujours l'appel Gemini sur Vertex AI via REST, avec authentification par jeton Google Cloud et outil `googleSearch`. À chaque analyse 4H, le prompt lui demande notamment :

- une prévision directionnelle à 24 heures par crypto et une probabilité de hausse ;
- une recommandation GO / NO_GO sur chaque cassure observée ;
- une raison et les risques, avec recherche de contexte macro, flux, positionnement, actualités et sentiment ;
- son propre portefeuille papier indépendant, avec action, stop, cible et durée maximale.

Ce sont plusieurs missions à la fois. Le prompt n'est pas un test minimal du gain incrémental du filtre sur la stratégie de référence.

### Analyste 4H + renfort 1H

Le module [`scanner/ai_combo.py`](../../scanner/ai_combo.py) duplique en grande partie le mécanisme pour le portefeuille combiné 4H/1H. Il peut exécuter des analyses lors de clôtures 4H et de certains événements de cassure 1H.

Les deux modules consignent les tokens déclarés par l'API, les sources et requêtes disponibles dans la réponse, les prévisions puis leurs résultats, et les trades du portefeuille papier IA. Ils ne sont pas connectés à une voie d'ordre pour décider ou modifier l'exécution ; le prompt indique qu'il s'agit d'une expérience shadow.

## 2. La désactivation est effective au niveau applicatif

Dans [`config/strategy.json`](../../config/strategy.json) :

- `aiAnalyst.enabled = false` : `ai_analyst.run()` s'arrête immédiatement avec `ai: disabled`.
- `trendCombo.enabled = false` et `trendCombo.aiEnabled = false` : `ai_combo.run()` s'arrête avec `ai-combo: disabled`.
- Le portefeuille `trendCombo` est également désactivé.

Le workflow [`.github/workflows/scanner.yml`](../../.github/workflows/scanner.yml) invoque toujours les commandes d'analyste et a des étapes d'authentification Google Cloud qui ne dépendent que de la configuration GCP, pas des interrupteurs IA. Les appels au modèle sont empêchés par le garde-fou de configuration dans Python ; l'authentification/initialisation d'étapes peut tout de même se produire. C'est un petit coût d'exécution à rationaliser séparément, sans toucher à l'exécution paper.

Les sorties publiées `data/ai-analyst.json` et `data/ai-combo.json` ne sont pas mises à jour lorsque le module sort tout de suite parce qu'il est désactivé. Leur snapshot constaté est daté du **7 décembre 2026** : il ne faut donc pas le présenter comme une analyse IA courante.

## 3. Volume réellement enregistré dans les anciens snapshots

| Mesure | Analyste 4H | Analyste 4H + 1H |
|---|---:|---:|
| Analyses sauvegardées | 188 | 202 |
| Fenêtre de clôtures | 4 nov. – 7 déc. 2026 | 5 nov. – 7 déc. 2026 |
| Tokens d'entrée déclarés cumulés | 758 651 | 848 040 |
| Tokens totaux déclarés cumulés | 2 164 305 | 2 422 670 |
| Moyenne totale par analyse | 11 512 | 11 993 |
| Prévisions directionnelles scorées, hors NEUTRAL | 453 | 533 |
| Taux de direction correct déclaré | 57,62 % | 64,54 % |
| Brier déclaré (référence aléatoire 0,25) | 0,2433 | 0,2364 |
| Trades du portefeuille IA papier | 52 | 56 |
| Equity papier marquée dans le snapshot | 612,66 | 584,57 |

Les deux portefeuilles affichent respectivement environ +22,5 % et +16,9 % dans le snapshot. **Ces performances ne sont pas une preuve de rentabilité** : elles couvrent une période courte, ne constituent pas une comparaison appariée robuste à une référence identique et n'établissent pas que le LLM améliore la performance du portefeuille système.

Les résultats GO / NO_GO sont également des échantillons réduits et parfois corrélés. Par exemple, pour le premier analyste, le snapshot affiche 21 sorties closes pour les signaux avec avis GO et 14 avec avis NO_GO ; ce n'est pas assez pour valider un filtre et sélectionner un prompt. Le modèle a pu avoir accès à des événements et sources dont la qualité de capture historique doit être vérifiée.

## 4. Ce que ces résultats disent — et ne disent pas

- Les prédictions de direction sont légèrement meilleures que la référence Brier aléatoire 0,25 dans ces snapshots. Cela ne démontre ni calibration fiable, ni rentabilité tradable.
- Le portefeuille IA autonome n'est pas le bon critère principal : il combine une stratégie différente, des stops/cibles générés et une autre chronologie d'entrée.
- La bonne question est : **sur les mêmes candidats du moteur, le filtre IA évite-t-il plus de pertes qu'il ne supprime de gains, avec amélioration nette hors échantillon ?**
- Il faut comparer les signaux acceptés et rejetés de la stratégie de référence, et mesurer les contrefactuels des signaux rejetés sans supposer qu'ils auraient tous obtenu le prix d'entrée simulé.
- Les statistiques du snapshot ne permettent pas d'isoler l'effet du web search, de la prévision directionnelle, de l'avis GO / NO_GO ou du portefeuille propre de l'IA.

## 5. Faiblesses d'architecture de l'ancien mode

1. Prompt très large ; la réponse mélange directions, probabilités, explications, décisions de cassure, propositions de trades et portefeuille IA.
2. L'outil `googleSearch` est disponible sur l'analyse, ce qui ajoute une dépense potentielle et une forte variabilité de latence.
3. `maxOutputTokens = 8192`, `timeoutSeconds = 150`, `maxAttemptsPerBar = 3` ; garde-fous utiles mais généreux pour un simple veto.
4. `temperature = 1.0` et réponse JSON contrôlée par validation postérieure, sans schéma de sortie contraint dans la requête.
5. Appel séparé pour le portefeuille 4H et le portefeuille 4H + 1H, qui risque de redoubler des analyses proches.
6. Le workflow continue même si les étapes IA échouent (`continue-on-error: true`) ; cela protège le scan principal, mais il faut un statut visible séparé et ne pas traiter une absence de résultat comme une autorisation implicite.
7. Le snapshot historique peut être périmé alors que l'IA est désactivée.

## Décision d'audit

**Garder le code existant en référence et laisser l'IA désactivée.** Ne pas le supprimer avant la comparaison historique, mais ne pas le réactiver tel quel. Construire ensuite un chemin minimal « candidate → contexte événementiel structuré → veto/abstention » avec une seule finalité mesurable. Aucun paramètre de trading n'a été changé dans le cadre de cet audit.
