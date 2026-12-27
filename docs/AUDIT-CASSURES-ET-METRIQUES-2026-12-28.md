# Audit des cassures et correction des métriques — 28 décembre 2026

## Décision de sécurité

**Aucun paramètre de stratégie active n'a été changé.** Ce changement concerne le calcul et la documentation des statistiques du scanner 15 min, les tests de ce calcul et ce rapport. Aucun fichier de configuration de stratégie, générateur de signaux, moteur de portefeuille, gestion du risque, ordre ou secret n'a été modifié. Aucun backtest supplémentaire n'a été exécuté.

## 1. Corrections techniques effectuées

Commit du moteur de métriques : `fc3baf93c1293e390bb699f252766f1a5406da6c`  
Commit des tests : `7d906cd4ec2bd37318a94f2b241ce3e7defd5786`

Fichiers :
- [`scanner/performance.py`](../scanner/performance.py)
- [`tests/test_performance.py`](../tests/test_performance.py)

Changements :
1. Ajout de `closedTradeStats`, qui inclut les sorties par TP, SL **et durée maximale** (`CANCELLED`) dès lors qu'un R réalisé est enregistré. Les signaux `EXPIRED` n'ont pas déclenché d'entrée et les cas `AMBIGUOUS` n'ont pas d'ordre de sortie déterminé : ils ne sont pas assimilés à des trades clôturés ordinaires.
2. Les statistiques historiques `winRate`, `expectancyR` et `profitFactor` restent TP/SL uniquement afin de ne pas changer silencieusement leur définition. Le nouveau bloc `closedTradeStats` expose parallèlement la vue complète des trades clôturés.
3. Les métriques nettes n'utilisent plus le R brut comme substitut quand les champs de coûts sont absents. `netCoverage`, `costsModelled`, `costsPartiallyModelled` et `netSampleSize` exposent la couverture.
4. Ajout d'une ventilation `byDataSource` pour séparer les lignes `manual`, `replay` et toute source inconnue.
5. Le calcul Monte-Carlo ne mélange plus de R nets et bruts dans une seule série. Si la couverture net n'est pas complète, le Monte-Carlo global reste en brut et `monteCarloNet` est `null`.
6. Le champ historique `slippage.avgPct` mesure en réalité l'écart entre le prix d'entrée simulé et le prix de déclenchement. Il est explicitement documenté comme tel, avec `actualExecutionSlippageAvailable: false`, car nous n'avons pas de flux de fills réels qui permettrait de mesurer le slippage d'exécution.

### Conséquence pour les stratégies

Les calculs sont invoqués après la production et le suivi des signaux, dans le chemin de génération du rapport de performance. Ils ne servent pas à déterminer si une cassure est prise ou rejetée. Les modifications ne changent donc ni les entrées, ni les sorties, ni le sizing, ni les filtres des portefeuilles actifs ; elles changent uniquement l'analyse affichée et les champs de rapport dérivés.

## 2. Couverture des données avant correction

Le snapshot des signaux examiné était généré le 27 décembre 2026 à 23:01:40 UTC :

| Source | Signaux | TP/SL clôturés | Sorties durée max | TP/SL/temps avec R net et coût renseignés |
|---|---:|---:|---:|---:|
| `replay` | 139 | 52 | 50 | 0 sur 102 sorties |
| `manual` | 299 | 92 | 112 | 204 sur 204 sorties |
| **Total** | **438** | **144** | **162** | **204 sur 306 sorties** |

En plus : 131 signaux ont expiré sans entrée et un signal était encore dans l'état `TRIGGERED`. Les 306 sorties clôturées contiennent donc bien des résultats par durée maximale qui méritent une vue distincte.

L'ancien rapport annonçait `costsModelled: true` dès qu'au moins une ligne avait un coût. Il pouvait ensuite compléter les lignes anciennes sans données de coût par leur R brut, tout en les agrégeant dans des champs nommés net. C'est désormais interdit : le rapport affiche la couverture et conserve les données brutes sans les présenter comme nettes.

Les nombres de clôtures ci-dessus décrivent un snapshot de données, pas une mesure de performance obtenue par un nouveau backtest. L'absence de coût dans les lignes `replay` signifie « coût non documenté dans ces résultats », pas « coût égal à zéro ».

## 3. Audit des cassures prises et rejetées

Les fichiers de simulation existants ont été analysés sans les rejouer et sans modifier leurs paramètres.

### Tendance 4H — témoin EMA200, stop 2 ATR

Période du portefeuille visible : 4 novembre – 27 décembre 2026.

- 73 évaluations : 21 cassures prises, 52 rejetées.
- 21 trades clôturés : 8 gagnants et 13 perdants ; capital papier 500 → environ 611,10, soit +22,22 % ; drawdown maximal déclaré 16,80 %.
- Les 21 trades pris étaient des shorts. 9 trades en novembre ont rapporté environ +96,20 unités, alors que les 12 trades de décembre n'ont rapporté qu'environ +14,90. Le résultat est fortement concentré sur la séquence baissière.
- 33 rejets mentionnaient un conflit avec la tendance BTC. Parmi les 28 résultats simulés clôturés concernés, aucun n'était positif et le R net simulé moyen était d'environ −0,93 R. C'est un signal favorable au filtre pendant cette période, mais aucune validation de sa capacité à protéger les cassures courtes ou à éviter les faux rejets en régime haussier n'en découle.
- 19 rejets étaient dus uniquement au volume et ont un résultat shadow clôturé : 5 positifs, moyenne environ +0,32 R. Sur ce petit échantillon, 14 cassures avec volume relatif ≤ 1,5x ont eu une moyenne d'environ +0,74 R ; 3 cassures de 1,5x à 1,75x ont eu une moyenne d'environ −0,75 R ; 2 cassures entre 1,75x et 2x ont eu une moyenne d'environ −1,05 R.
- Un seul rejet mentionnait un financement saturé.

**Interprétation :** garder EMA200 et le seuil 2x comme référence. Le petit sous-échantillon de volume ne justifie pas de choisir un seuil plus bas ou plus haut ; les cas sont corrélés entre cryptos et proviennent d'une période très spécifique.

### Optimisé 2 ATR — stop 2 ATR, EMA300, risque 2 % en 4H / 1 % en 1H

- Livre 4H : 5 trades pris, 1 positif, 4 négatifs ; capital papier global du portefeuille optimisé à environ 473,87, soit −5,23 % depuis 500.
- 36 cassures 4H rejetées : 31 résultats shadow clôturés, dont 6 positifs ; moyenne environ −0,55 R.
- Livre 1H : 55 évaluations, une seule entrée prise et 54 rejetées. Les 54 résultats shadow sont clôturés, avec 10 positifs et une moyenne d'environ −0,67 R. Beaucoup de rejets proviennent de la règle « seulement si une position 4H est déjà ouverte dans le même sens » et du plafond de places par direction.

**Interprétation :** ce nombre de trades est trop faible pour valider l'EMA300, le risque doublé ou l'efficacité du renfort 1H. Ne pas assouplir les plafonds de portefeuille juste pour augmenter le nombre d'entrées.

### Optimisé 1,5 ATR

- Livre 4H : 3 trades pris, aucun positif ; 26 rejetés, tous avec résultat shadow clôturé, un seul positif et moyenne d'environ −0,90 R.
- Livre 1H : aucune entrée ; 36 rejets shadow clôturés, aucun positif et moyenne d'environ −1,07 R.

**Interprétation :** trois trades 4H ne permettent pas de conclure que 1,5 ATR est mauvais ou que 2 ATR est meilleur. Les périodes et le contexte d'initialisation doivent être identiques avant toute comparaison.

## 4. Protocole d'essais documenté — sans changement de stratégie active

1. **Réparer et valider les métriques** : exécuter les tests automatisés, puis laisser un scan normal régénérer les rapports afin que le site consomme les nouveaux champs.
2. **Comparer les sorties par source** : `manual` séparément de `replay`, et afficher explicitement les échantillons couverts par les coûts.
3. **Comparaisons à paramètres gelés** sur une période strictement commune :
   - stop 1,5 ATR contre 2 ATR ;
   - seuil volume 1,5x, 1,75x et 2x ;
   - filtre de tendance tel qu'il existe dans chaque moteur, sans confondre EMA200 de `trend4h` et EMA300 de `trend_opti` ;
   - activation ou désactivation du renfort 1H comme facteur séparé, en maintenant fixes les règles 4H.
4. Pour chaque comparaison, conserver l'ensemble des signaux acceptés et rejetés, les R réalisés par durée maximale, les frais, le financement, une hypothèse de slippage séparée, le drawdown, la performance par actif/régime et une période chronologique hors échantillon. Tester aussi des coûts ×2.
5. Ne choisir aucune valeur sur la base de cette seule fenêtre. Préenregistrer les variantes et critères avant de comparer ; ne pas sélectionner EMA, ATR ou volume parmi de nombreuses valeurs sur les mêmes données et présenter le meilleur résultat comme robuste.

**Statut :** analyse des snapshots terminée ; correction du moteur de métriques et tests ajoutés. La suite CI a passé **321 tests** sous Python 3.11 et 3.12. Aucun nouveau backtest n'a été exécuté, aucun paramètre actif n'a été modifié. Le scan papier déclenché par le changement de code est suivi séparément ; il ne s'agit pas d'une modification de stratégie.

Le workflow de sécurité a également signalé des vulnérabilités de dépendance connues dans `filelock 4.2.7` depuis `requirements-security.txt`. Ce constat est distinct des changements de métriques ; les dépendances n'ont pas été modifiées dans le cadre de cet audit.

Le workflow [BTC scan — run 5325](https://github.com/cfr6fpxy8c-svg/TR_opti/actions/runs/52186920801) s'est terminé avec succès et a régénéré les rapports : `data/performance.json` et `frontend/data/performance.json` exposent maintenant `closedTradeStats`, `netCoverage` et `byDataSource`. Comme le dépôt déclenche aussi son workflow habituel de scan/paper sur un push de code, ce run a exécuté les mises à jour des portefeuilles papier et la copie habituelle sur **Binance Futures démo**. Cela peut synchroniser l'état de test/démo, mais n'envoie pas d'ordres sur le compte réel ; les règles et paramètres des stratégies n'ont pas changé.


## 5. Remédiation de l'audit de dépendances — 28 décembre 2026

Le workflow de sécurité n° 46 avait échoué à l'étape `pip-audit` avec 30 avis connus rattachés à `filelock 4.2.7`. Les avis renvoyaient à une correction à partir de `4.3.0` (par exemple [CVE-2026-144352 sur OSV](https://osv.dev/vulnerability/CVE-2026-144352)). La cause était donc une dépendance transitive de l'outillage CI, et non 30 défauts du code métier du scanner.

Correctif appliqué :
- [`requirements-security.in`](../requirements-security.in) impose désormais `filelock==4.7.0` ;
- [`requirements-security.txt`](../requirements-security.txt) verrouille cette version et ses empreintes SHA-256 publiées par PyPI ; la version 4.7.0 a été publiée avec provenance attestée le 18 décembre 2026 ([PyPI](https://pypi.org/project/filelock/4.7.0/)).
- Commits : [`7148394`](https://github.com/cfr6fpxy8c-svg/TR_opti/commit/71483940a9b760ed7cc36ce98fd1afd3107de60d) (lock vérifié), [`f62ad25`](https://github.com/cfr6fpxy8c-svg/TR_opti/commit/f62ad25c5f370268de2a39b3c256c9ec847ddaf5) (contrainte directe).

### Vérification après correction

- [Workflow sécurité n° 48](https://github.com/cfr6fpxy8c-svg/TR_opti/actions/runs/52187748144) : **succès**. L'installation avec `--require-hashes`, Bandit, `pip-audit`, tests anti-injection front-end, validation des workflows et scan des secrets/historique ont tous terminé avec succès.
- [Workflow tests n° 84](https://github.com/cfr6fpxy8c-svg/TR_opti/actions/runs/52187748185) : **succès** sous Python 3.11 et 3.12.
- `requirements.in` est explicitement documenté comme développement seulement et indique que le scanner Python n'a pas de dépendances tierces à l'exécution. La vulnérabilité concernait l'outillage d'audit CI transitif ; il fallait néanmoins la corriger pour assainir la chaîne de livraison.

**Portée et limite** : l'audit de dépendances actuel ne signale plus de vulnérabilité connue dans les exigences analysées, et tous les contrôles de ce workflow ont réussi. Cela ne démontre pas l'absence de toute vulnérabilité imaginable dans l'application, les données, le compte cloud ou les règles d'exécution. Avant tout passage à l'argent réel, il faut effectuer une revue distincte de préparation à la production : permissions minimales des clés API (retraits désactivés), secrets, plafonds d'exposition et de perte, contrôle des ordres en doublon, réconciliation des positions avec le courtier, arrêt d'urgence, alertes et comportement quand les données/l'API deviennent indisponibles. **Aucun ordre réel n'a été émis par ce correctif** ; aucune stratégie ni aucun paramètre actif n'a été changé.
