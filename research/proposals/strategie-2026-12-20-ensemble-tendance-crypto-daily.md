# Candidate du 20 décembre 2026 — Compression de volatilité 5 min + régime 1 h

**Statut :** proposée à tester — non validée, aucun backtest exécuté.  
**Recherche quotidienne :** GPT-6 Luna, effort de raisonnement **Max** (configuration de la tâche planifiée).  
**Objectif :** tester une stratégie intraday indépendante des stratégies de référence 4 h/1 h, sans augmenter le risque pour viser artificiellement 2 M€.

## Résumé

Une seule piste aujourd'hui : expansion de volatilité après compression en 5 minutes, filtrée par le régime de tendance en 1 heure.

La synthèse publique docs/SYNTHESE-RECHERCHE.md, consultée sur le dépôt TR_opti et mise à jour le 18 décembre 2026, couvre notamment les cassures, les filtres de volume, les stratégies multi-timeframes et les régimes de volatilité. Elle ne permet donc pas de revendiquer une nouveauté absolue. Le registre local research/knowledge/REGISTRE.md et les preuves locales détaillées n'étant pas disponibles dans ce contexte, la nouveauté exacte reste à vérifier.

## 1. Hypothèse à tester

**Compression 5 min → cassure → suivi de tendance**

- **Marché initial :** BTC/USDT perpétuel.
- **Signaux :** bougies 5 min.
- **Filtre de régime :** bougies 1 h.

Après une période de faible volatilité, une cassure accompagnée d'une activité inhabituelle pourrait produire un mouvement directionnel assez ample pour absorber les coûts de transaction. Le filtre horaire cherche à éviter les cassures à contre-tendance. C'est une hypothèse économique à falsifier, pas un avantage démontré.

Cette piste étudie si le passage d'un marché comprimé à une phase d'expansion apporte une information prédictive supplémentaire, plutôt que d'optimiser une nouvelle fois les stops ATR.

## 2. Règles déterministes proposées

Les paramètres ci-dessous constituent une spécification expérimentale initiale à figer avant de consulter les résultats.

### A. Filtre de régime — 1 heure

- Calculer l'EMA 200 sur les bougies 1 h clôturées.
- Autoriser les positions longues si la clôture 1 h est au-dessus de l'EMA 200 et si l'EMA est supérieure à sa valeur 24 bougies 1 h auparavant.
- Autoriser les positions courtes selon les conditions inverses.
- Sinon, ne prendre aucune position.

### B. Compression — 5 minutes

- Calculer la largeur des bandes de Bollinger (20 périodes, 2 écarts-types), divisée par la moyenne mobile centrale.
- Définir une compression lorsque cette largeur est inférieure ou égale au 10e percentile des 288 dernières observations, compression incluse.
- La compression doit avoir été détectée au cours des 12 dernières bougies 5 min.

### C. Déclenchement — 5 minutes

- **Long :** clôture au-dessus du plus haut des 20 bougies précédentes, hors bougie de signal.
- **Short :** clôture sous le plus bas des 20 bougies précédentes.
- Le volume de la bougie de signal doit être supérieur à 1,5 fois la médiane des volumes des 20 bougies précédentes.
- La direction doit être autorisée par le filtre 1 h.
- Exécuter au premier prix disponible de la bougie suivante, en appliquant les coûts et le slippage.

### D. Gestion de position

- Stop initial à 1,5 × ATR(14) calculé sur 5 min, à partir du prix d'entrée.
- Sortie si la clôture franchit le canal opposé des 10 bougies précédentes.
- Sortie temporelle après 48 bougies 5 min (4 heures), si aucune sortie n'a eu lieu.
- Aucun renfort, aucune martingale et aucun déplacement du stop dans le sens défavorable.
- Une seule position à la fois sur BTC/USDT pour ce premier test.

**Prévention du look-ahead bias :** les 20 bougies du canal, les 288 observations du percentile et les 24 bougies de pente doivent être calculées uniquement à partir de données déjà clôturées. Si le stop et la sortie sont touchés dans une même bougie et que leur ordre est inconnu, utiliser des données plus fines ou appliquer l'hypothèse défavorable.

## 3. Données et coûts

| Élément | Exigence |
|---|---|
| Actif initial | BTC/USDT perpétuel |
| Historique | 7 ans si disponible et de qualité suffisante |
| Données de signal | OHLCV 5 min et 1 h synchronisées |
| Données de contrôle | Funding historique, frais du marché et idéalement spread historique |
| Capital initial | 500 €, ou 500 USDT si le moteur TR_opti travaille dans cette devise ; ne pas confondre les deux |
| Risque | Identique à la référence ATR 1.5, selon ses règles exactes de dimensionnement |
| Frais de base | 10 points de base par côté |
| Slippage de base | 5 points de base par côté |
| Stress test | 20 bps de frais + 10 bps de slippage par côté, avec funding applicable |

Ces coûts sont des hypothèses de départ, pas des mesures observées du marché. Vérifier qu'ils sont adaptés à l'exchange et au type d'ordre simulé. Pour du scalping, un modèle limité aux seules bougies peut sous-estimer le spread, les exécutions manquées et les mouvements rapides.

Le funding doit être appliqué aux positions qui traversent les échéances de financement. Si les données 5 min ou l'historique de funding sont insuffisants, signaler le test comme incomplet plutôt que comme une validation sur sept ans.

## 4. Protocole de validation

1. **Contrôle préalable :** vérifier les données, leur couverture temporelle, les doublons, les trous de cotation et le traitement des bougies incomplètes. Rechercher la règle exacte dans les résultats locaux lorsqu'ils seront accessibles.
2. **Comparaison équitable :** exécuter la stratégie proposée et la référence ATR 1.5 sur les mêmes dates, avec le même capital, les mêmes règles de risque, les mêmes coûts et les mêmes conventions de clôture des positions.
3. **Valeur ajoutée du filtre :** tester aussi la même cassure 5 min sans filtre horaire, afin de mesurer si le filtre 1 h améliore les résultats plutôt que de simplement réduire le nombre de trades.
4. **Validation chronologique :** utiliser une période de développement, des fenêtres hors échantillon et une validation walk-forward. Les paramètres doivent être fixés avant chaque fenêtre de validation.
5. **Robustesse :** répéter avec les coûts doublés, par année et par régime de marché. Tester quelques paramètres voisins préétablis pour vérifier que le résultat ne dépend pas d'un réglage isolé.

Pour le filtre 1 h, chaque signal ne devient disponible qu'à la clôture de sa bougie horaire. Une entrée 5 min ne peut utiliser que la dernière bougie 1 h entièrement clôturée à cet instant. Aucun calcul rétroactif ne doit donner accès à une valeur future.

## 5. Critères de décision

Produire pour chaque variante :

- CAGR et capital final ;
- drawdown maximal ;
- Sharpe et Sortino ;
- profit factor et espérance nette par trade ;
- taux de réussite et nombre de trades ;
- exposition, durée moyenne des positions et coûts cumulés ;
- stabilité annuelle et sensibilité au doublement des coûts.

Rejeter la piste si l'espérance nette est négative, si l'avantage disparaît hors échantillon, si le résultat repose sur une période isolée, ou si le drawdown, le levier ou le risque de ruine se détériorent matériellement sans compensation convaincante.

Une amélioration par rapport à ATR 1.5 ne sera retenue que si elle est reproductible et économiquement pertinente. Une baisse du drawdown ou une diversification utile peut aussi justifier l'étude, même sans capital final supérieur.

## 6. État de la recherche

**Décision : proposition à tester, pas stratégie validée.**

- **Hypothèse testable :** règles d'entrée et de sortie définies, avec une justification liée à l'expansion de volatilité.
- **Nouveauté non confirmée :** les familles de cassure, volume et multi-timeframes sont déjà présentes dans la synthèse. La combinaison exacte compression 5 min + pente EMA 1 h reste à vérifier dans le registre et les résultats locaux.
- **Premier contrôle technique nécessaire :** confirmer que le moteur sait traiter des données 5 min sans look-ahead bias, avec frais, slippage et funding réalistes. Si les données ne permettent pas un test fiable, commencer par ce contrôle avant toute simulation longue.

## Sources et références

- Dépôt : https://github.com/cfr6fpxy8c-svg/TR_opti
- Synthèse : https://github.com/cfr6fpxy8c-svg/TR_opti/blob/main/docs/SYNTHESE-RECHERCHE.md

Aucun backtest n'a été exécuté dans le cadre de cette recherche avant l'enregistrement de cette fiche. Aucun ordre réel, aucune modification de stratégie active et aucune action sur un compte ou secret ne sont autorisés par cette proposition.
