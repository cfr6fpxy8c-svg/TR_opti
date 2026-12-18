# Synthèse des recherches de stratégies

Mise à jour : 18 décembre 2026. Document de travail destiné à éviter les doublons
et à transmettre la méthode de recherche. Les résultats sont des simulations,
pas des gains réalisés ni des garanties.

## Comment utiliser cette synthèse

Avant de tester une idée, rechercher son nom **et sa règle exacte** ci-dessous :
actifs, période, unité de temps, entrée, sortie, stop, taille, frais et moteur.
Un même nom peut désigner des expériences différentes. Les familles résumées
ne prouvent pas que toutes leurs combinaisons ont été testées.

Ce document est un index de synthèse, **pas un inventaire exhaustif de chaque
paramètre**. Certains anciens scripts n'ont ni protocole ni résultat identifié.
Si les détails ne figurent pas ici et que les sources locales ne sont pas
accessibles, conclure « à vérifier », pas « jamais testé ».

Les éléments de preuve détaillés restent sur la machine de recherche, sous
`research/`, dossier non publié. Les noms de campagnes ci-dessous permettent
de les retrouver dans `research/results/` et dans le registre local
`research/knowledge/REGISTRE.md`. Un assistant mobile qui ne voit que ce
document ne peut pas consulter ces preuves sans accès supplémentaire.

## Objectif et état des pistes

Objectif de recherche : atteindre **2 M EUR de valeur estimée avant fiscalité**,
puis clôturer intégralement. L'épuisement du capital est un échec. Aucun
résultat historique ne garantit la survie du capital ou l'atteinte future.

| Piste | État au 18/12/2026 | Lecture |
|---|---|---|
| Optimisé 4H/1H, stop 2/2 ATR | Référence en simulation ; miroir Binance démo | Demi-place pour le renfort 1H. Ce miroir ne teste pas le 1,5 ATR. |
| Optimisé 4H/1H, stop 1,5/1,5 ATR | Simulation papier distincte | Gain historique supérieur, mais baisse et sensibilité aux coûts plus fortes. |
| Stop 2 ATR en 4H / 1,5 ATR en 1H | Candidate exploratoire, non déployée | Compromis à étudier ; ne satisfait pas tous les anciens garde-fous. |
| 1,5/1,5 ATR, entrée 1H 300, sortie 4H 16 | Candidate exploratoire, non déployée | Franchissement historique estimé de 2 M EUR en nominal, pas sous coûts doublés ni impact étudiés. |

« Déployé » dans ce document ne signifie pas argent réel. Aucun résultat de
recherche n'autorise à modifier une stratégie active ou à envoyer un ordre.

## Référence et conventions comparables

Sauf indication contraire, la référence récente est l'optimisé **2 ATR aux deux
unités** sur BTC, ETH, XRP, BNB et SOL : cassures 4H/1H de 20/160 bougies,
sorties de canal 10/40, filtre BTC EMA300, volume relatif > 2 et financement
modélisé. Risque cible à l'entrée : 2 % du capital pour le 4H, 1 % pour le
renfort 1H. Trois places par sens ; une position 4H compte une place et un
renfort une demi-place. Plafond d'exposition à l'entrée : 5 fois le capital
disponible selon le moteur de recherche.

Conventions des principales campagnes :

- Départ fictif de **500 USDT**, bénéfices réinvestis, pas d'apport ni retrait.
- Frais nominaux **0,05 %** et glissement défavorable **0,025 %**, chacun par
  exécution ; financement historique modélisé. Coûts doublés : frais **et**
  glissement doublés. Le retard d'une heure est un scénario distinct.
- Historique principal : données disponibles depuis 2019, selon l'actif, jusqu'au
  **04/11/2026 à 12 h UTC**. Période récente : 01/11/2024 à cette même borne,
  redémarrée à 500 USDT sans position ; les indicateurs peuvent utiliser le passé.
- Capital final : positions restantes fermées fictivement en fin de période.
  Baisse maximale, ou drawdown (DD) : baisse du capital valorisé depuis son
  sommet ; la mesure horaire peut manquer des creux intrahoraires.
- Résultats en USDT, pas en euros. Un scénario de change constant
  **1 USDT = 0,9 EUR** est fictif : 500 USDT représentent alors 450 EUR.
  Conversion, frais de conversion, retrait et fiscalité ne sont pas simulés.

Ces conventions ne s'appliquent pas automatiquement aux études spot, actions,
indices ou aux anciennes versions : vérifier chaque protocole.

## Comparaisons principales

| Variante | Historique : capital / DD | Récent : capital / DD | Récent, coûts doublés |
|---|---:|---:|---:|
| 2/2 ATR, référence | 698 376 / 51,04 % | 2 374 / 48,79 % | 1 797 |
| 1,5/1,5 ATR | 1 134 814 / 54,13 % | 2 707 / 54,13 % | 1 613 |
| 2 ATR 4H / 1,5 ATR 1H | 913 307 / 51,64 % | 2 515 / 48,96 % | 1 776 |
| 1,5/1,5, entrée 1H 300 | 1 339 651 / 53,58 % | 2 743 / 53,58 % | 1 699 |
| 1,5/1,5, entrée 1H 320 | 1 317 146 / 53,58 % | 2 776 / 53,58 % | 1 724 |
| 1,5/1,5, sortie 4H 16 | 2 097 972 / 55,83 % | 2 749 / 55,83 % | 1 538 |
| 1,5/1,5, entrée 300 + sortie 16 | 2 178 377 / 53,83 % | 2 640 / 53,83 % | 1 555 |

Montants en USDT ; capital de départ 500 USDT pour chaque période. La variante
2/1,5 a une baisse historique légèrement supérieure à la référence 2/2 ; elle
est un compromis exploratoire, pas la plus sûre de toutes les variantes.

Avec le change fictif à 0,9 EUR/USDT, la sortie 16 seule et les combinaisons
entrée 300 ou 320 + sortie 16 franchissent momentanément 2 M EUR **estimés**
après frais et glissement de clôture en nominal. Le moteur ne ferme pas les
positions au seuil. Aucune des variantes testées dans cette campagne ne franchit
ce seuil dans les scénarios complets à coûts doublés ou à impact. Le financement
dû exactement à l'heure de l'observation n'est pas ajouté à l'estimation.

Les entrées 300 et 320 sont une zone à investiguer, pas un optimum démontré.
La sortie 16 est un pic sensible à ses voisins, aux frais et aux dates de départ.
Exemple : depuis janvier 2025, entrée 300 + sortie 16 termine à 729 USDT
contre 1 005 pour la référence 1,5/1,5. Les périodes ont déjà été examinées.

## Registre des essais par famille

Les conclusions ci-dessous sont celles des protocoles nommés, pas des vérités
générales sur les familles.

| Famille ou hypothèse | Ce qui a déjà été essayé | Conclusion dans le périmètre testé | Sources locales sous `research/results/` |
|---|---|---|---|
| Sélection et stagnation | Rang par volume, distance à EMA50 ou force de cassure ; ordre inversé ; sortie après 8 ou 12 bougies et seuil 0 ou 0,5 R | Aucune variante retenue ; avantage des cassures non confirmé en sélection annuelle. | `selection-synthesis-2026-11-16.txt` |
| Paramètres de tendance et interactions | Sens, shorts réduits, volume relatif 1,5/2,5, canaux d'entrée et sortie, stops 1,5/2,5/3 ATR et voisins, EMA BTC 200/400, momentum, risque variable, priorisation et interactions | Certaines améliorations historiques échouent sur les périodes récentes ou coûts. Le plafond 0,1 % du volume horaire précédent est une hypothèse causale, pas une preuve de liquidité. | `million-synthesis-2026-11-16.txt`, `million-study-2026-11-16.json`, `million-followup-2026-11-16.json` |
| Exécution et sorties | Objectifs en R, sorties partielles, protection au prix d'entrée, resserrement, contrôles de frais, financement, retard, liquidité et filtres de marché | Comparer les règles et moteurs exacts ; pas de carnet historique ni liquidation exacte. | `exit-study-2026-11-16.json`, `execution-cost-audit-summary-2026-11-16.txt` |
| Opti v2 : places et renforts | Plafonds par sens, budgets de risque, renfort 1H indépendant et exemption BTC ; demi-place pour renfort | La demi-place passe le protocole de cette campagne ; les données ont déjà servi à d'autres recherches. | `opti-v2-2026-12-02/` |
| Opti v3 : poches et journalier | Débordement du plafond, poches combo 70/30 et 50/50 avec ou sans rééquilibrage ; livre journalier ajouté ou remplaçant le 4H | Aucune des 10 hypothèses retenue selon le protocole. | `opti-v3-2026-12-03/` |
| Opti v4 : voisins et univers | Stop 1,5 ATR, priorité aux cassures, sortie 4H 15, shorts réduits, poids du renfort 1/4 et 3/4, univers étendu à 9 cryptos | Aucune des 8 variantes retenue selon le protocole et le contrôle annuel. | `opti-v4-2026-12-03/` |
| Diversification et nouvelles familles | Portage du financement spot/perpétuel ; tendance multi-horizons ; poches de 30 % ; stratégie multi-actifs et poche ETF | Aucune des 9 variantes de la campagne nouvelles familles retenue ; résultats et risques propres à chaque moteur. | `new-strategies-2026-12-07/`, `multiasset-2026-12-08/` |
| Retour à la moyenne | Déviation relative à la volatilité, filtre de financement et témoin sans filtre | Aucune des 9 variantes retenue ; peu de trades et toutes perdantes sur la vérification. | `mean-reversion-2026-12-07/` |
| Breadth | Majorité des cryptos au-dessus ou au-dessous de leur EMA300 | Non retenu selon les critères de baisse et d'années chaînées. | `breadth-2026-12-08/` |
| SMA7 | Filtre d'entrée SMA simple 7 sur 4H ; sortie sur SMA7 ; combinaison des deux | Filtre d'entrée et sortie non retenus dans les tests effectués. | `sma7-filter-2026-12-16/`, `sma7-exit-2026-12-16/` |
| ATR dynamique et différencié | ATR1,5 ou 2,5 selon régime, initialisation 2 ; stops 4H/1H 1,5/2 et 2/1,5 ; limite de distance d'entrée 0,25 ATR | ATR dynamique non retenu ; 2/1,5 conservé comme piste exploratoire, pas validé. | `atr-regime-2026-12-16/`, `entry-atr-2026-12-16/` |
| Objectif 2 M et contrôle du risque | 26 configurations : risques 1,5/0,75 et 1/0,5 %, réduction au drawdown, levier 3, volume, entrées/sorties, EMA, places, renforts, asymétrie, prise partielle, objectif 4 R et protection à 2 R | Aucun objectif EUR certifié. La sortie 15 mérite une investigation ; volume 1,5 est très sensible aux pertes et aux coûts. | `objectif-2m-2026-12-16/`, `objectif-2m-stress-2026-12-16/` |
| Voisinages 1,5 ATR | Sortie 4H 12/14/15/16/17/18/20 ; sortie 1H 20/30/50/60 ; entrée 4H 10/15/25/30/40 ; entrée 1H 80/100/120/140/160/200/240/260/280/300/320 ; volume 1,5/1,75/2,25/2,5 ; EMA BTC 200/250/350/400/450 ; risques et cinq interactions autour de sortie 15 | Zone d'entrée 300–320 exploratoire ; sortie 16 sensible. Le second contrôle est défini après lecture des premiers résultats. | `voisinage-15atr-2026-12-16/`, `voisinage-15atr-controles-2026-12-16/` |
| Robustesse 300/320 et sortie 16 | Deux références, entrées 300/320, sortie 16 et deux combinaisons ; années indépendantes, dates de départ, coûts, retard et impact séparés | Sept variantes, 140 simulations ; aucun seuil de 2 M EUR robuste dans les stress coûts doublés ou impact. | `robustesse-300-320-2026-12-16/` |
| Autres marchés et capital | Rotation spot, autres marchés, actions et indices intraday ; apports et budgets mensuels | Expériences distinctes, pas de conclusion universelle ni équivalence automatique avec les futures crypto. | `spot-rotation-2026-11-16/`, `other-markets-2026-11-16/`, `equity-intraday-2026-11-16/`, `annual-contributions-2026-11-16/`, `capital-target-2026-11-16/`, `monthly-budget-2026-11-17/` |

## Méthode à appliquer aux prochains tests

1. **Vérifier l'existant** : rechercher ici puis dans les protocoles locaux si
   accessibles ; noter les similitudes et les paramètres jamais vérifiés.
2. **Formuler l'hypothèse avant calcul** : règle, référence, actifs, dates,
   frais, décision et limites. Figer les paramètres, le code et l'empreinte
   des données avant la campagne ; ne pas écraser un protocole antérieur.
3. **Vérifier les données et le moteur** : qualité et disponibilité par actif,
   chronologie causale sans données futures, financement, cohérence comptable et
   reproduction des références. Documenter les écarts avec la production.
4. **Comparer à conditions égales** : capital et dates identiques, positions
   initiales précisées, positions de fin fermées ou valorisées explicitement.
   Montrer capital, DD, nombre de trades et frais, pas seulement le meilleur gain.
5. **Tester la robustesse** : années séparées et départs différents ; coûts
   doublés, retard et impact comme scénarios distincts ; comparer aussi les
   paramètres voisins et les périodes défavorables. Les tests après lecture
   des résultats sont exploratoires.
6. **Évaluer l'objectif** : préciser devise et change, frais de sortie,
   financement, clôture hypothétique ou réelle. Un seuil observé au cours du
   backtest ne signifie pas que le capital final est supérieur au seuil.
7. **Conclure et tracer** : conserver les échecs, résultats, limites et décision.
   Mettre à jour cette synthèse et le registre local ; demander une nouvelle
   validation avant tout changement de stratégie, ordre ou déploiement.

## Limites communes à ne pas oublier

- Les mêmes années ont été examinées à de nombreuses reprises : ce n'est pas
  une validation indépendante. L'univers de cryptos survivantes crée un biais.
- Le moteur de recherche n'est pas parfaitement équivalent à la production.
  Liquidation, paliers de marge, carnet historique, latence, pannes et prix
  d'exécution ne sont pas reproduits exactement.
- Un stop ne garantit ni son prix d'exécution ni l'absence de liquidation.
  Aucune probabilité future de ruine ou de succès ne découle de ces essais.
- Les données et preuves locales ne sont pas incluses dans ce document ; leur
  absence du dépôt ne prouve pas qu'elles n'existent pas.
