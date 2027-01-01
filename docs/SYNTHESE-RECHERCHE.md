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

## Inventaire détaillé des simulations identifiables

Annexe de la synthèse : chaque ligne correspond à un résultat enregistré,
pas forcément à une stratégie distincte. Les mêmes variantes sont souvent
recalculées sur d'autres périodes ou scénarios ; ne pas additionner ces lignes.
Les règles, moteurs et périodes diffèrent entre études. Les identifiants sont
conservés tels quels pour rechercher les doublons dans les preuves locales.

Capital = `equity` enregistré ; DD = `maxDrawdownPct` ou, si absent,
`markedDrawdownPct` (DD sur capital valorisé), en %. `—` signifie absent.
Les résultats sont arrondis à deux décimales ; ils ne sont ni des gains réels
ni des garanties. Les paramètres non retrouvés automatiquement ne sont pas
inventés. Les sources mentionnées restent locales et ne sont pas publiées.
Les règles communes, les scénarios et les limites sont à lire avec la
synthèse ; les paramètres affichés ci-dessous ne décrivent pas toujours
l'ensemble des règles ni les changements propres à chaque scénario.
Les contrôles marqués `posthoc` ont été choisis après examen de résultats :
ils ne constituent pas une validation indépendante.
Périmètre extrait : 2042 résultats dans 42 fichiers ; 211 résultats sans paramètres associés automatiquement.
La date 1970 dans certains protocoles est une borne technique, et non le
début réel des données ; celui-ci dépend de l'actif et de sa disponibilité.

Cet inventaire couvre les fichiers structurés explicitement listés ici,
pas tous les anciens scripts ni toutes les études : un script sans résultat
retrouvé ne prouve pas qu'un test a été exécuté. Les contrôles dont le format
n'a pas pu être interprété ne figurent pas dans les tableaux. En particulier,
les contrôles opti v4 `04-stop15-equal-dd-posthoc.json`,
`06-exit-bar-rule-posthoc.json` et `07-combo-exits-posthoc.json`
contiennent des tableaux numériques dont les colonnes restent à confirmer.
La métrique DD et les paramètres ne sont pas forcément enregistrés pour
chaque ligne ; un identifiant P ne garantit pas une configuration complète.

### candidate-reference-same-engine-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 12.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `full / reference` | 594 298.36 | 51.18 | 847 | — |
| `full / stop_only` | 1 285 376.49 | 56.72 | 914 | — |
| `full / candidate` | 1 463 498.73 | 47.25 | 915 | — |
| `2024-11 / reference` | 2 128.88 | 49.01 | 281 | — |
| `2024-11 / stop_only` | 2 615.29 | 55.02 | 303 | — |
| `2024-11 / candidate` | 2 615.29 | 55.02 | 303 | — |
| `2025 / reference` | 977.28 | 49.01 | 266 | — |
| `2025 / stop_only` | 980.24 | 55.02 | 288 | — |
| `2025 / candidate` | 980.24 | 55.02 | 288 | — |
| `2026 / reference` | 670.17 | 49.01 | 122 | — |
| `2026 / stop_only` | 684.61 | 55.02 | 130 | — |
| `2026 / candidate` | 684.61 | 55.02 | 130 | — |

Paramètres individuels : non retrouvés automatiquement.


### million-study-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 123.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `training / opti_reference` | 139 943.14 | 51.17 | 566 | P1 |
| `training / long_only` | 65 804.09 | 48.68 | 326 | P2 |
| `training / short_half_size` | 104 285.89 | 49.64 | 566 | P3 |
| `training / long_only_rank_breakout` | 72 116.71 | 46.38 | 327 | P4 |
| `training / four_hour_only` | 69 523.18 | 48.20 | 474 | P5 |
| `training / risk_split_1_5_1_5` | 137 259.55 | 49.41 | 566 | P6 |
| `training / risk_split_1_2` | 128 202.04 | 47.83 | 566 | P7 |
| `training / own_ema200_confirmation` | 104 195.42 | 50.51 | 547 | P8 |
| `training / volume_1.5` | 495 710.57 | 43.21 | 674 | P9 |
| `training / volume_2.5` | 170 563.05 | 44.95 | 436 | P10 |
| `training / entry4_10` | 197 016.79 | 53.59 | 623 | P11 |
| `training / entry4_40` | 156 942.29 | 55.27 | 495 | P12 |
| `training / entry1_80` | 136 680.71 | 53.80 | 589 | P13 |
| `training / entry1_240` | 129 494.05 | 48.17 | 552 | P14 |
| `training / trail4_15` | 161 490.84 | 46.78 | 528 | P15 |
| `training / trail4_20` | 198 101.98 | 52.90 | 499 | P16 |
| `training / trail1_60` | 160 837.13 | 50.47 | 551 | P17 |
| `training / trail1_80` | 152 816.91 | 50.47 | 544 | P18 |
| `training / stop_1.5ATR` | 246 356.67 | 56.71 | 611 | P19 |
| `training / stop_2.5ATR` | 80 540.20 | 40.79 | 541 | P20 |
| `training / stop_3.0ATR` | 36 575.25 | 39.49 | 529 | P21 |
| `training / btc_ema_200` | 148 274.69 | 53.38 | 600 | P22 |
| `training / btc_ema_400` | 79 145.88 | 50.67 | 548 | P23 |
| `training / volatility_reduce_only` | 98 056.76 | 49.59 | 566 | P24 |
| `training / drawdown_reduce_only` | 33 739.64 | 33.19 | 566 | P25 |
| `training / momentum_7d` | 42 252.52 | 55.09 | 817 | P26 |
| `training / momentum_28d` | 6 997.92 | 59.01 | 539 | P27 |
| `training / long_momentum_28d` | 9 615.16 | 40.93 | 300 | P28 |
| `training / control_risk_x1_25` | 334 291.07 | 58.86 | 566 | P29 |
| `training / control_risk_x1_5` | 723 543.88 | 65.37 | 565 | P30 |
| `full / opti_reference` | 522 508.17 | 51.17 | 843 | P1 |
| `full / long_only` | 276 319.99 | 48.69 | 479 | P2 |
| `full / short_half_size` | 427 716.13 | 49.64 | 843 | P3 |
| `full / long_only_rank_breakout` | 269 677.95 | 51.34 | 482 | P4 |
| `full / four_hour_only` | 200 512.24 | 48.53 | 718 | P5 |
| `full / risk_split_1_5_1_5` | 531 769.71 | 49.41 | 843 | P6 |
| `full / risk_split_1_2` | 501 309.22 | 47.83 | 843 | P7 |
| `full / own_ema200_confirmation` | 367 231.61 | 50.51 | 821 | P8 |
| `full / volume_1.5` | 1 220 820.20 | 62.76 | 998 | P9 |
| `full / volume_2.5` | 526 697.76 | 44.95 | 659 | P10 |
| `full / entry4_10` | 533 926.17 | 53.66 | 924 | P11 |
| `full / entry4_40` | 436 173.87 | 55.34 | 742 | P12 |
| `full / entry1_80` | 464 160.93 | 53.80 | 877 | P13 |
| `full / entry1_240` | 450 737.60 | 48.21 | 826 | P14 |
| `full / trail4_15` | 609 757.91 | 50.61 | 791 | P15 |
| `full / trail4_20` | 696 853.58 | 54.30 | 751 | P16 |
| `full / trail1_60` | 608 089.11 | 50.47 | 826 | P17 |
| `full / trail1_80` | 561 881.83 | 50.47 | 817 | P18 |
| `full / stop_1.5ATR` | 1 060 958.32 | 56.71 | 910 | P19 |
| `full / stop_2.5ATR` | 206 105.33 | 47.93 | 812 | P20 |
| `full / stop_3.0ATR` | 106 799.46 | 39.49 | 785 | P21 |
| `full / btc_ema_200` | 464 591.72 | 53.38 | 909 | P22 |
| `full / btc_ema_400` | 260 893.20 | 50.67 | 807 | P23 |
| `full / volatility_reduce_only` | 379 744.44 | 49.59 | 843 | P24 |
| `full / drawdown_reduce_only` | 46 351.50 | 33.19 | 843 | P25 |
| `full / momentum_7d` | 135 889.42 | 55.09 | 1 207 | P26 |
| `full / momentum_28d` | 14 705.55 | 61.06 | 795 | P27 |
| `full / long_momentum_28d` | 28 314.19 | 43.90 | 429 | P28 |
| `full / control_risk_x1_25` | 1 422 103.76 | 58.86 | 842 | P29 |
| `full / control_risk_x1_5` | 3 115 168.47 | 65.37 | 838 | P30 |
| `later / opti_reference` | 1 866.86 | 49.02 | 277 | P1 |
| `later / long_only` | 2 099.57 | 48.69 | 153 | P2 |
| `later / short_half_size` | 2 050.69 | 42.31 | 277 | P3 |
| `later / long_only_rank_breakout` | 1 869.73 | 51.34 | 155 | P4 |
| `later / four_hour_only` | 1 442.05 | 45.20 | 244 | P5 |
| `later / risk_split_1_5_1_5` | 1 937.10 | 43.76 | 277 | P6 |
| `later / risk_split_1_2` | 1 955.15 | 38.71 | 277 | P7 |
| `later / own_ema200_confirmation` | 1 762.23 | 48.59 | 274 | P8 |
| `later / volume_1.5` | 1 231.38 | 62.76 | 324 | P9 |
| `later / volume_2.5` | 1 544.00 | 44.84 | 223 | P10 |
| `later / entry4_10` | 1 355.03 | 51.67 | 301 | P11 |
| `later / entry4_40` | 1 389.60 | 48.66 | 247 | P12 |
| `later / entry1_80` | 1 697.98 | 49.53 | 288 | P13 |
| `later / entry1_240` | 1 740.38 | 48.21 | 274 | P14 |
| `later / trail4_15` | 1 887.90 | 50.61 | 263 | P15 |
| `later / trail4_20` | 1 813.88 | 49.11 | 251 | P16 |
| `later / trail1_60` | 1 890.39 | 49.71 | 275 | P17 |
| `later / trail1_80` | 1 875.18 | 50.08 | 272 | P18 |
| `later / stop_1.5ATR` | 2 153.30 | 55.03 | 299 | P19 |
| `later / stop_2.5ATR` | 1 279.52 | 47.93 | 271 | P20 |
| `later / stop_3.0ATR` | 1 460.00 | 36.84 | 256 | P21 |
| `later / btc_ema_200` | 1 566.66 | 49.94 | 309 | P22 |
| `later / btc_ema_400` | 1 648.18 | 44.67 | 259 | P23 |
| `later / volatility_reduce_only` | 1 936.35 | 47.56 | 277 | P24 |
| `later / drawdown_reduce_only` | 1 165.62 | 32.03 | 277 | P25 |
| `later / momentum_7d` | 1 608.06 | 51.78 | 390 | P26 |
| `later / momentum_28d` | 1 050.71 | 50.92 | 256 | P27 |
| `later / long_momentum_28d` | 1 472.37 | 40.57 | 129 | P28 |
| `later / control_risk_x1_25` | 2 127.04 | 56.53 | 276 | P29 |
| `later / control_risk_x1_5` | 2 152.72 | 64.06 | 273 | P30 |
| `stress / opti_reference / fullDoubleCosts` | 267 629.71 | 55.09 | 843 | P1 |
| `stress / opti_reference / fullDelayedEntry1h` | 486 783.34 | 46.64 | 845 | P1 |
| `stress / opti_reference / laterDoubleCosts` | 1 443.08 | 53.17 | 277 | P1 |
| `stress / opti_reference / laterDelayedEntry1h` | 1 620.46 | 46.64 | 280 | P1 |
| `stress / opti_reference / calendarYearsFlatStart / 2020` | 2 889.16 | 35.40 | 94 | P1 |
| `stress / opti_reference / calendarYearsFlatStart / 2021` | 3 701.07 | 45.54 | 90 | P1 |
| `stress / opti_reference / calendarYearsFlatStart / 2022` | 981.91 | 26.99 | 109 | P1 |
| `stress / opti_reference / calendarYearsFlatStart / 2023` | 1 655.29 | 35.04 | 137 | P1 |
| `stress / opti_reference / calendarYearsFlatStart / 2024` | 1 077.76 | 51.17 | 140 | P1 |
| `stress / opti_reference / calendarYearsFlatStart / 2025` | 739.40 | 42.38 | 143 | P1 |
| `stress / opti_reference / calendarYearsFlatStart / 2026` | 587.42 | 49.02 | 118 | P1 |
| `stress / volume_1.5 / fullDoubleCosts` | 549 175.65 | 66.18 | 999 | P9 |
| `stress / volume_1.5 / fullDelayedEntry1h` | 1 357 882.16 | 56.90 | 989 | P9 |
| `stress / volume_1.5 / laterDoubleCosts` | 908.13 | 66.18 | 324 | P9 |
| `stress / volume_1.5 / laterDelayedEntry1h` | 1 119.82 | 56.90 | 322 | P9 |
| `stress / volume_1.5 / calendarYearsFlatStart / 2020` | 3 635.01 | 43.21 | 127 | P9 |
| `stress / volume_1.5 / calendarYearsFlatStart / 2021` | 5 885.38 | 42.27 | 105 | P9 |
| `stress / volume_1.5 / calendarYearsFlatStart / 2022` | 889.03 | 28.20 | 142 | P9 |
| `stress / volume_1.5 / calendarYearsFlatStart / 2023` | 2 149.33 | 36.64 | 150 | P9 |
| `stress / volume_1.5 / calendarYearsFlatStart / 2024` | 1 354.55 | 43.08 | 157 | P9 |
| `stress / volume_1.5 / calendarYearsFlatStart / 2025` | 706.50 | 43.76 | 159 | P9 |
| `stress / volume_1.5 / calendarYearsFlatStart / 2026` | 405.07 | 62.76 | 145 | P9 |
| `stress / control_risk_x1_5 / fullDoubleCosts` | 1 166 943.82 | 69.45 | 838 | P30 |
| `stress / control_risk_x1_5 / fullDelayedEntry1h` | 2 567 249.08 | 61.52 | 840 | P30 |
| `stress / control_risk_x1_5 / laterDoubleCosts` | 1 478.95 | 68.13 | 273 | P30 |
| `stress / control_risk_x1_5 / laterDelayedEntry1h` | 1 545.96 | 61.52 | 278 | P30 |
| `stress / control_risk_x1_5 / calendarYearsFlatStart / 2020` | 4 768.72 | 45.26 | 95 | P30 |
| `stress / control_risk_x1_5 / calendarYearsFlatStart / 2021` | 6 464.76 | 51.83 | 90 | P30 |
| `stress / control_risk_x1_5 / calendarYearsFlatStart / 2022` | 1 259.10 | 37.37 | 109 | P30 |
| `stress / control_risk_x1_5 / calendarYearsFlatStart / 2023` | 2 577.68 | 47.21 | 135 | P30 |
| `stress / control_risk_x1_5 / calendarYearsFlatStart / 2024` | 1 197.91 | 65.37 | 140 | P30 |
| `stress / control_risk_x1_5 / calendarYearsFlatStart / 2025` | 805.86 | 56.01 | 142 | P30 |
| `stress / control_risk_x1_5 / calendarYearsFlatStart / 2026` | 502.85 | 64.06 | 115 | P30 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=true; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=0.5; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=true; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="breakout"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.015; risk4=0.015; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.02; risk4=0.01; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P8` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=true; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P9` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=1.5
- `P10` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.5
- `P11` : btc_ema=300; channel1=160; channel4=10; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P12` : btc_ema=300; channel1=160; channel4=40; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P13` : btc_ema=300; channel1=80; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P14` : btc_ema=300; channel1=240; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P15` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P16` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=20; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P17` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=60; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P18` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=80; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P19` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P20` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P21` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=3.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P22` : btc_ema=200; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P23` : btc_ema=400; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P24` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="volatility"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P25` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="drawdown"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P26` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="momentum_cross"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=42; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P27` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="momentum_cross"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P28` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="momentum_cross"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=true; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P29` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.0125; risk4=0.025; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P30` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.015; risk4=0.03; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### million-followup-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 58.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / interact_vol1.5_stop1.5 / training` | 1 233 016.48 | 48.44 | 749 | P1 |
| `results / interact_vol1.5_stop1.5 / later` | 1 377.89 | 68.08 | 348 | P1 |
| `results / interact_vol1.5_stop1.5 / full` | 3 397 922.72 | 68.08 | 1 097 | P1 |
| `results / interact_vol1.5_stop2.5 / training` | 186 565.71 | 39.65 | 641 | P2 |
| `results / interact_vol1.5_stop2.5 / later` | 991.10 | 56.97 | 310 | P2 |
| `results / interact_vol1.5_stop2.5 / full` | 369 809.09 | 56.97 | 951 | P2 |
| `results / interact_vol2.5_stop1.5 / training` | 299 133.44 | 48.07 | 468 | P3 |
| `results / interact_vol2.5_stop1.5 / later` | 1 833.07 | 50.66 | 239 | P3 |
| `results / interact_vol2.5_stop1.5 / full` | 1 096 667.84 | 50.66 | 707 | P3 |
| `results / interact_vol2.5_stop2.5 / training` | 86 180.74 | 40.85 | 418 | P4 |
| `results / interact_vol2.5_stop2.5 / later` | 1 196.49 | 41.77 | 218 | P4 |
| `results / interact_vol2.5_stop2.5 / full` | 206 228.99 | 41.77 | 636 | P4 |
| `results / interact_trails15_60 / training` | 173 263.34 | 51.26 | 507 | P5 |
| `results / interact_trails15_60 / later` | 1 888.26 | 50.25 | 260 | P5 |
| `results / interact_trails15_60 / full` | 654 331.18 | 51.26 | 767 | P5 |
| `results / interact_stop1_5_trail15 / training` | 308 520.61 | 55.72 | 572 | P6 |
| `results / interact_stop1_5_trail15 / later` | 2 069.49 | 55.42 | 290 | P6 |
| `results / interact_stop1_5_trail15 / full` | 1 276 958.63 | 55.72 | 862 | P6 |
| `results / neighbor_volume_1.25 / training` | 659 355.79 | 42.11 | 708 | P7 |
| `results / neighbor_volume_1.25 / later` | 1 131.88 | 62.03 | 347 | P7 |
| `results / neighbor_volume_1.25 / full` | 1 492 623.55 | 62.03 | 1 055 | P7 |
| `results / neighbor_volume_1.75 / training` | 435 151.13 | 46.19 | 617 | P8 |
| `results / neighbor_volume_1.75 / later` | 1 440.62 | 59.64 | 308 | P8 |
| `results / neighbor_volume_1.75 / full` | 1 253 776.92 | 59.64 | 925 | P8 |
| `results / neighbor_stop_1.25 / training` | 246 954.15 | 64.94 | 666 | P9 |
| `results / neighbor_stop_1.25 / later` | 2 203.31 | 64.14 | 314 | P9 |
| `results / neighbor_stop_1.25 / full` | 1 088 231.62 | 64.94 | 980 | P9 |
| `results / neighbor_stop_1.75 / training` | 265 033.54 | 56.13 | 578 | P10 |
| `results / neighbor_stop_1.75 / later` | 2 095.09 | 53.27 | 287 | P10 |
| `results / neighbor_stop_1.75 / full` | 1 110 539.56 | 56.13 | 865 | P10 |
| `validation / opti_reference / fullDoubleCosts` | 267 629.71 | 55.09 | 843 | P11 |
| `validation / opti_reference / fullDelayedEntry` | 486 783.34 | 46.64 | 845 | P11 |
| `validation / opti_reference / laterDoubleCosts` | 1 443.08 | 53.17 | 277 | P11 |
| `validation / opti_reference / laterDelayedEntry` | 1 620.46 | 46.64 | 280 | P11 |
| `validation / opti_reference / liquidityAudit` | 522 508.17 | 51.17 | 843 | P11 |
| `validation / opti_reference / capOnePercentPreviousHour` | 591 487.55 | 51.02 | 843 | P11 |
| `validation / opti_reference / capTenthPercentPreviousHour` | 598 096.52 | 45.54 | 843 | P11 |
| `validation / volume_1.5 / fullDoubleCosts` | 549 175.65 | 66.18 | 999 | P12 |
| `validation / volume_1.5 / fullDelayedEntry` | 1 357 882.16 | 56.90 | 989 | P12 |
| `validation / volume_1.5 / laterDoubleCosts` | 908.13 | 66.18 | 324 | P12 |
| `validation / volume_1.5 / laterDelayedEntry` | 1 119.82 | 56.90 | 322 | P12 |
| `validation / volume_1.5 / liquidityAudit` | 1 220 820.20 | 62.76 | 998 | P12 |
| `validation / volume_1.5 / capOnePercentPreviousHour` | 1 779 976.31 | 51.95 | 998 | P12 |
| `validation / volume_1.5 / capTenthPercentPreviousHour` | 973 055.22 | 42.70 | 998 | P12 |
| `validation / stop_1.5ATR / fullDoubleCosts` | 300 177.45 | 64.85 | 923 | P13 |
| `validation / stop_1.5ATR / fullDelayedEntry` | 820 974.28 | 55.08 | 917 | P13 |
| `validation / stop_1.5ATR / laterDoubleCosts` | 1 360.81 | 60.48 | 303 | P13 |
| `validation / stop_1.5ATR / laterDelayedEntry` | 2 076.09 | 54.68 | 304 | P13 |
| `validation / stop_1.5ATR / liquidityAudit` | 1 060 958.32 | 56.71 | 910 | P13 |
| `validation / stop_1.5ATR / capOnePercentPreviousHour` | 1 492 514.93 | 55.92 | 911 | P13 |
| `validation / stop_1.5ATR / capTenthPercentPreviousHour` | 1 363 909.99 | 47.23 | 911 | P13 |
| `validation / interact_vol2.5_stop1.5 / fullDoubleCosts` | 423 922.73 | 54.76 | 713 | P3 |
| `validation / interact_vol2.5_stop1.5 / fullDelayedEntry` | 952 558.65 | 47.57 | 709 | P3 |
| `validation / interact_vol2.5_stop1.5 / laterDoubleCosts` | 1 227.54 | 54.76 | 242 | P3 |
| `validation / interact_vol2.5_stop1.5 / laterDelayedEntry` | 1 691.70 | 47.47 | 243 | P3 |
| `validation / interact_vol2.5_stop1.5 / liquidityAudit` | 1 096 667.84 | 50.66 | 707 | P3 |
| `validation / interact_vol2.5_stop1.5 / capOnePercentPreviousHour` | 1 257 047.27 | 48.07 | 708 | P3 |
| `validation / interact_vol2.5_stop1.5 / capTenthPercentPreviousHour` | 873 321.20 | 48.07 | 708 | P3 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=1.5
- `P2` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=1.5
- `P3` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.5
- `P4` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.5
- `P5` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=60; trail4=15; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=1.25
- `P8` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=1.75
- `P9` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.25; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P10` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.75; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P11` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P12` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=1.5
- `P13` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### million-execution-check-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 6.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / reference / full` | 521 646.36 | 51.17 | 843 | — |
| `results / reference / later` | 1 867.03 | 49.02 | 277 | — |
| `results / volume2_5_stop1_5 / full` | 1 094 738.88 | 50.66 | 707 | — |
| `results / volume2_5_stop1_5 / later` | 1 833.18 | 50.66 | 239 | — |
| `results / stop1_5_cap0_1pct / full` | 1 362 098.31 | 47.23 | 911 | — |
| `results / stop1_5_cap0_1pct / later` | 2 153.73 | 55.03 | 299 | — |

Paramètres individuels : non retrouvés automatiquement.


### million-liquidity-check-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 17.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `neighbors / 0.0005 / full` | 1 048 636.38 | 46.92 | 911 | — |
| `neighbors / 0.0005 / later` | 2 153.30 | 55.03 | 299 | — |
| `neighbors / 0.002 / full` | 1 670 380.43 | 48.84 | 911 | — |
| `neighbors / 0.002 / later` | 2 153.30 | 55.03 | 299 | — |
| `yearly / 2020` | 4 265.22 | 40.10 | 100 | — |
| `yearly / 2021` | 4 186.26 | 47.23 | 103 | — |
| `yearly / 2022` | 1 277.76 | 32.91 | 117 | — |
| `yearly / 2023` | 1 388.33 | 46.29 | 148 | — |
| `yearly / 2024` | 1 245.09 | 56.71 | 148 | — |
| `yearly / 2025` | 724.39 | 48.09 | 157 | — |
| `yearly / 2026` | 563.39 | 55.03 | 126 | — |
| `nominal / full` | 1 363 909.99 | 47.23 | 911 | — |
| `nominal / later` | 2 153.30 | 55.03 | 299 | — |
| `doubleCosts / full` | 578 850.04 | 55.76 | 924 | — |
| `doubleCosts / later` | 1 360.81 | 60.48 | 303 | — |
| `entryDelayed1h / full` | 1 040 202.00 | 47.82 | 918 | — |
| `entryDelayed1h / later` | 2 076.09 | 54.68 | 304 | — |

Paramètres individuels : non retrouvés automatiquement.


### million-candidate-check-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 29.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `neighbors / local_vol2.25_stop1.4 / full` | 1 238 581.45 | 57.07 | 834 | P1 |
| `neighbors / local_vol2.25_stop1.4 / later` | 2 188.57 | 57.07 | 271 | P1 |
| `neighbors / local_vol2.25_stop1.5 / full` | 1 518 771.65 | 50.65 | 801 | P2 |
| `neighbors / local_vol2.25_stop1.5 / later` | 2 272.12 | 50.09 | 265 | P2 |
| `neighbors / local_vol2.25_stop1.6 / full` | 973 960.01 | 49.77 | 797 | P3 |
| `neighbors / local_vol2.25_stop1.6 / later` | 2 009.80 | 49.77 | 264 | P3 |
| `neighbors / local_vol2.5_stop1.4 / full` | 895 807.41 | 54.42 | 728 | P4 |
| `neighbors / local_vol2.5_stop1.4 / later` | 1 837.81 | 54.42 | 244 | P4 |
| `neighbors / local_vol2.5_stop1.6 / full` | 693 274.94 | 49.80 | 703 | P5 |
| `neighbors / local_vol2.5_stop1.6 / later` | 1 585.35 | 49.80 | 238 | P5 |
| `neighbors / local_vol2.75_stop1.4 / full` | 696 604.33 | 51.16 | 629 | P6 |
| `neighbors / local_vol2.75_stop1.4 / later` | 2 279.11 | 48.37 | 208 | P6 |
| `neighbors / local_vol2.75_stop1.5 / full` | 980 311.22 | 51.64 | 616 | P7 |
| `neighbors / local_vol2.75_stop1.5 / later` | 2 206.81 | 45.21 | 207 | P7 |
| `neighbors / local_vol2.75_stop1.6 / full` | 682 838.95 | 51.48 | 609 | P8 |
| `neighbors / local_vol2.75_stop1.6 / later` | 2 004.01 | 44.84 | 205 | P8 |
| `leaveOneAssetOut / BTCUSDT` | 164 012.31 | 49.98 | 620 | — |
| `leaveOneAssetOut / ETHUSDT` | 325 662.89 | 57.16 | 660 | — |
| `leaveOneAssetOut / XRPUSDT` | 447 002.90 | 45.93 | 654 | — |
| `leaveOneAssetOut / BNBUSDT` | 182 187.50 | 48.79 | 650 | — |
| `leaveOneAssetOut / SOLUSDT` | 631 958.90 | 49.23 | 655 | — |
| `calendarYears / 2020` | 5 504.64 | 37.19 | 74 | — |
| `calendarYears / 2021` | 2 738.39 | 48.07 | 72 | — |
| `calendarYears / 2022` | 1 034.41 | 31.55 | 93 | — |
| `calendarYears / 2023` | 2 553.00 | 29.68 | 113 | — |
| `calendarYears / 2024` | 1 173.12 | 42.62 | 118 | — |
| `calendarYears / 2025` | 619.81 | 44.71 | 129 | — |
| `calendarYears / 2026` | 603.38 | 50.66 | 97 | — |
| `lowerRisk` | 59 660.99 | 37.00 | 711 | — |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.4; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.25
- `P2` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.25
- `P3` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.6; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.25
- `P4` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.4; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.5
- `P5` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.6; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.5
- `P6` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.4; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.75
- `P7` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.75
- `P8` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.6; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.75

### execution-cost-audit-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 108.

Repères de période : periodEnd : 2026-11-16T00:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / reference / legacy_hourly_funding / full` | 594 948.76 | 51.17 | 847 | P1 |
| `results / reference / legacy_hourly_funding / recent` | 2 129.38 | 49.02 | 281 | P1 |
| `results / reference / settlement_marks / full` | 594 298.36 | 51.18 | 847 | P1 |
| `results / reference / settlement_marks / recent` | 2 128.88 | 49.01 | 281 | P1 |
| `results / reference / fee_only_double / full` | 364 965.31 | 54.07 | 847 | P1 |
| `results / reference / fee_only_double / recent` | 1 763.28 | 52.11 | 281 | P1 |
| `results / reference / slippage_10bp / full` | 314 573.84 | 54.39 | 852 | P1 |
| `results / reference / slippage_10bp / recent` | 1 647.27 | 53.96 | 283 | P1 |
| `results / reference / double_costs / full` | 303 086.99 | 55.10 | 847 | P1 |
| `results / reference / double_costs / recent` | 1 638.53 | 53.16 | 281 | P1 |
| `results / reference / entry_delay1h / full` | 553 892.80 | 46.63 | 850 | P1 |
| `results / reference / entry_delay1h / recent` | 1 848.20 | 46.63 | 285 | P1 |
| `results / reference / adverse_funding / full` | 285 035.30 | 53.28 | 847 | P1 |
| `results / reference / adverse_funding / recent` | 1 911.96 | 50.00 | 281 | P1 |
| `results / reference / current_exchange_filters / full` | 570 194.51 | 51.25 | 848 | P1 |
| `results / reference / current_exchange_filters / recent` | 2 094.30 | 49.10 | 281 | P1 |
| `results / reference / impact_stress / full` | 414 131.52 | 54.68 | 848 | P1 |
| `results / reference / impact_stress / recent` | 2 101.17 | 49.32 | 281 | P1 |
| `results / reference / combined_stress / full` | 80 737.81 | 62.90 | 859 | P1 |
| `results / reference / combined_stress / recent` | 1 266.60 | 52.53 | 285 | P1 |
| `results / candidate_1_36m / legacy_hourly_funding / full` | 1 465 866.30 | 47.23 | 915 | P2 |
| `results / candidate_1_36m / legacy_hourly_funding / recent` | 2 615.92 | 55.03 | 303 | P2 |
| `results / candidate_1_36m / settlement_marks / full` | 1 463 498.73 | 47.25 | 915 | P2 |
| `results / candidate_1_36m / settlement_marks / recent` | 2 615.29 | 55.02 | 303 | P2 |
| `results / candidate_1_36m / fee_only_double / full` | 901 078.96 | 50.97 | 915 | P2 |
| `results / candidate_1_36m / fee_only_double / recent` | 1 995.80 | 58.80 | 303 | P2 |
| `results / candidate_1_36m / slippage_10bp / full` | 570 510.35 | 55.17 | 933 | P2 |
| `results / candidate_1_36m / slippage_10bp / recent` | 1 561.65 | 61.67 | 309 | P2 |
| `results / candidate_1_36m / double_costs / full` | 632 806.34 | 55.79 | 927 | P2 |
| `results / candidate_1_36m / double_costs / recent` | 1 651.32 | 60.48 | 306 | P2 |
| `results / candidate_1_36m / entry_delay1h / full` | 1 103 126.06 | 47.84 | 922 | P2 |
| `results / candidate_1_36m / entry_delay1h / recent` | 2 545.72 | 54.68 | 308 | P2 |
| `results / candidate_1_36m / adverse_funding / full` | 808 249.55 | 51.10 | 915 | P2 |
| `results / candidate_1_36m / adverse_funding / recent` | 2 305.22 | 56.00 | 303 | P2 |
| `results / candidate_1_36m / current_exchange_filters / full` | 1 357 666.80 | 47.25 | 918 | P2 |
| `results / candidate_1_36m / current_exchange_filters / recent` | 2 542.86 | 55.66 | 304 | P2 |
| `results / candidate_1_36m / impact_stress / full` | 894 782.84 | 51.27 | 929 | P2 |
| `results / candidate_1_36m / impact_stress / recent` | 2 558.06 | 55.45 | 303 | P2 |
| `results / candidate_1_36m / combined_stress / full` | 121 564.37 | 64.03 | 931 | P2 |
| `results / candidate_1_36m / combined_stress / recent` | 1 424.89 | 61.56 | 310 | P2 |
| `results / risk_3_12m / legacy_hourly_funding / full` | 3 725 792.72 | 65.37 | 842 | P3 |
| `results / risk_3_12m / legacy_hourly_funding / recent` | 2 581.16 | 64.06 | 277 | P3 |
| `results / risk_3_12m / settlement_marks / full` | 3 720 501.15 | 65.38 | 842 | P3 |
| `results / risk_3_12m / settlement_marks / recent` | 2 580.46 | 64.05 | 277 | P3 |
| `results / risk_3_12m / fee_only_double / full` | 1 816 846.43 | 68.41 | 842 | P3 |
| `results / risk_3_12m / fee_only_double / recent` | 1 959.72 | 67.11 | 277 | P3 |
| `results / risk_3_12m / slippage_10bp / full` | 1 461 733.19 | 69.04 | 847 | P3 |
| `results / risk_3_12m / slippage_10bp / recent` | 1 771.01 | 69.04 | 279 | P3 |
| `results / risk_3_12m / double_costs / full` | 1 384 799.14 | 69.47 | 842 | P3 |
| `results / risk_3_12m / double_costs / recent` | 1 761.50 | 68.12 | 277 | P3 |
| `results / risk_3_12m / entry_delay1h / full` | 3 063 140.89 | 61.51 | 845 | P3 |
| `results / risk_3_12m / entry_delay1h / recent` | 1 850.56 | 61.51 | 283 | P3 |
| `results / risk_3_12m / adverse_funding / full` | 1 380 175.99 | 67.59 | 842 | P3 |
| `results / risk_3_12m / adverse_funding / recent` | 2 222.12 | 64.96 | 277 | P3 |
| `results / risk_3_12m / current_exchange_filters / full` | 6 045 094.45 | 64.93 | 845 | P3 |
| `results / risk_3_12m / current_exchange_filters / recent` | 2 554.06 | 64.23 | 277 | P3 |
| `results / risk_3_12m / impact_stress / full` | 1 087 250.86 | 74.60 | 845 | P3 |
| `results / risk_3_12m / impact_stress / recent` | 2 512.69 | 64.48 | 277 | P3 |
| `results / risk_3_12m / combined_stress / full` | 146 966.51 | 78.03 | 855 | P3 |
| `results / risk_3_12m / combined_stress / recent` | 1 146.81 | 67.07 | 282 | P3 |
| `results / combo_3_40m / legacy_hourly_funding / full` | 4 118 359.39 | 68.07 | 1 101 | P4 |
| `results / combo_3_40m / legacy_hourly_funding / recent` | 1 673.90 | 68.07 | 352 | P4 |
| `results / combo_3_40m / settlement_marks / full` | 4 115 025.79 | 68.07 | 1 101 | P4 |
| `results / combo_3_40m / settlement_marks / recent` | 1 673.51 | 68.07 | 352 | P4 |
| `results / combo_3_40m / fee_only_double / full` | 1 751 927.45 | 71.35 | 1 100 | P4 |
| `results / combo_3_40m / fee_only_double / recent` | 1 221.21 | 71.35 | 352 | P4 |
| `results / combo_3_40m / slippage_10bp / full` | 922 344.30 | 73.45 | 1 124 | P4 |
| `results / combo_3_40m / slippage_10bp / recent` | 988.72 | 73.45 | 360 | P4 |
| `results / combo_3_40m / double_costs / full` | 1 015 881.31 | 72.70 | 1 110 | P4 |
| `results / combo_3_40m / double_costs / recent` | 1 004.92 | 72.70 | 355 | P4 |
| `results / combo_3_40m / entry_delay1h / full` | 2 577 612.75 | 67.08 | 1 097 | P4 |
| `results / combo_3_40m / entry_delay1h / recent` | 1 425.73 | 67.08 | 356 | P4 |
| `results / combo_3_40m / adverse_funding / full` | 1 392 002.60 | 68.92 | 1 100 | P4 |
| `results / combo_3_40m / adverse_funding / recent` | 1 455.18 | 68.92 | 352 | P4 |
| `results / combo_3_40m / current_exchange_filters / full` | 5 644 355.23 | 59.94 | 1 106 | P4 |
| `results / combo_3_40m / current_exchange_filters / recent` | 1 660.75 | 68.24 | 352 | P4 |
| `results / combo_3_40m / impact_stress / full` | 710 907.70 | 78.86 | 1 125 | P4 |
| `results / combo_3_40m / impact_stress / recent` | 1 631.52 | 68.42 | 352 | P4 |
| `results / combo_3_40m / combined_stress / full` | 107 702.11 | 75.51 | 1 113 | P4 |
| `results / combo_3_40m / combined_stress / recent` | 781.99 | 72.90 | 357 | P4 |
| `rollingStarts / reference / 2020` | 539 540.82 | 51.18 | 840 | P1 |
| `rollingStarts / reference / 2021` | 93 545.15 | 51.18 | 746 | P1 |
| `rollingStarts / reference / 2022` | 12 754.78 | 51.18 | 654 | P1 |
| `rollingStarts / reference / 2023` | 6 973.90 | 51.18 | 543 | P1 |
| `rollingStarts / reference / 2024` | 2 105.34 | 51.18 | 406 | P1 |
| `rollingStarts / reference / 2025` | 977.28 | 49.01 | 266 | P1 |
| `rollingStarts / reference / 2026` | 670.17 | 49.01 | 122 | P1 |
| `rollingStarts / candidate_1_36m / 2020` | 1 327 728.94 | 47.25 | 908 | P2 |
| `rollingStarts / candidate_1_36m / 2021` | 184 004.02 | 55.89 | 808 | P2 |
| `rollingStarts / candidate_1_36m / 2022` | 16 146.56 | 56.72 | 703 | P2 |
| `rollingStarts / candidate_1_36m / 2023` | 6 779.89 | 56.72 | 584 | P2 |
| `rollingStarts / candidate_1_36m / 2024` | 2 439.39 | 56.72 | 436 | P2 |
| `rollingStarts / candidate_1_36m / 2025` | 980.24 | 55.02 | 288 | P2 |
| `rollingStarts / candidate_1_36m / 2026` | 684.61 | 55.02 | 130 | P2 |
| `rollingStarts / risk_3_12m / 2020` | 3 246 945.52 | 65.38 | 835 | P3 |
| `rollingStarts / risk_3_12m / 2021` | 341 332.11 | 65.38 | 740 | P3 |
| `rollingStarts / risk_3_12m / 2022` | 26 813.99 | 65.38 | 648 | P3 |
| `rollingStarts / risk_3_12m / 2023` | 11 757.00 | 65.38 | 537 | P3 |
| `rollingStarts / risk_3_12m / 2024` | 2 278.57 | 65.38 | 402 | P3 |
| `rollingStarts / risk_3_12m / 2025` | 951.78 | 64.05 | 262 | P3 |
| `rollingStarts / risk_3_12m / 2026` | 603.14 | 64.05 | 119 | P3 |
| `rollingStarts / combo_3_40m / 2020` | 3 470 676.85 | 68.07 | 1 093 | P4 |
| `rollingStarts / combo_3_40m / 2021` | 215 044.99 | 68.07 | 959 | P4 |
| `rollingStarts / combo_3_40m / 2022` | 16 376.27 | 68.07 | 833 | P4 |
| `rollingStarts / combo_3_40m / 2023` | 8 418.99 | 68.07 | 678 | P4 |
| `rollingStarts / combo_3_40m / 2024` | 1 852.68 | 68.07 | 505 | P4 |
| `rollingStarts / combo_3_40m / 2025` | 663.19 | 68.07 | 329 | P4 |
| `rollingStarts / combo_3_40m / 2026` | 488.50 | 68.07 | 154 | P4 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; cap=null; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; cap=0.001; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; cap=null; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.015; risk4=0.03; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; cap=null; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=1.5

### extended-audit-verification-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 4.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `correctedAtOldEnd / reference` | 521 076.05 | 51.18 | 843 | — |
| `correctedAtOldEnd / candidate_1_36m` | 1 359 863.03 | 47.25 | 911 | — |
| `correctedAtOldEnd / risk_3_12m` | 3 103 289.88 | 65.38 | 838 | — |
| `correctedAtOldEnd / combo_3_40m` | 3 387 972.82 | 68.07 | 1 097 | — |

Paramètres individuels : non retrouvés automatiquement.


### selection-stagnation-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 30.

Repères de période : end : 2026-11-04T12:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `full / opti_reference` | 522 508.17 | 51.17 | 843 | P1 |
| `full / rank_volume` | 292 788.30 | 48.98 | 847 | P2 |
| `full / rank_trend` | 358 559.53 | 49.17 | 848 | P3 |
| `full / rank_breakout` | 567 961.65 | 48.65 | 846 | P4 |
| `full / stall_8bars_0R` | 446 167.42 | 54.32 | 899 | P5 |
| `full / stall_8bars_halfR` | 508 669.98 | 54.13 | 946 | P6 |
| `full / stall_12bars_halfR` | 417 825.97 | 52.70 | 926 | P7 |
| `full / reverse_order_control` | 288 626.25 | 51.66 | 853 | P8 |
| `stress / opti_reference / laterNominal` | 1 866.86 | 49.02 | 277 | P1 |
| `stress / opti_reference / laterDoubleCosts` | 1 443.08 | 53.17 | 277 | P1 |
| `stress / opti_reference / laterDelayedOneHour` | 1 620.46 | 46.64 | 280 | P1 |
| `stress / rank_volume / laterNominal` | 1 013.07 | 45.88 | 279 | P2 |
| `stress / rank_volume / laterDoubleCosts` | 782.06 | 50.23 | 279 | P2 |
| `stress / rank_volume / laterDelayedOneHour` | 908.96 | 42.98 | 282 | P2 |
| `stress / rank_trend / laterNominal` | 1 479.11 | 49.17 | 278 | P3 |
| `stress / rank_trend / laterDoubleCosts` | 1 140.87 | 53.29 | 278 | P3 |
| `stress / rank_trend / laterDelayedOneHour` | 1 356.25 | 44.77 | 282 | P3 |
| `stress / rank_breakout / laterNominal` | 1 765.90 | 48.65 | 278 | P4 |
| `stress / rank_breakout / laterDoubleCosts` | 1 366.07 | 52.81 | 278 | P4 |
| `stress / rank_breakout / laterDelayedOneHour` | 1 520.67 | 45.50 | 281 | P4 |
| `stress / stall_8bars_0R / laterNominal` | 2 242.76 | 54.32 | 290 | P5 |
| `stress / stall_8bars_0R / laterDoubleCosts` | 1 707.93 | 56.50 | 290 | P5 |
| `stress / stall_8bars_0R / laterDelayedOneHour` | 1 830.77 | 47.72 | 293 | P5 |
| `stress / stall_8bars_halfR / laterNominal` | 1 973.55 | 54.13 | 303 | P6 |
| `stress / stall_8bars_halfR / laterDoubleCosts` | 1 457.83 | 56.36 | 304 | P6 |
| `stress / stall_8bars_halfR / laterDelayedOneHour` | 2 033.81 | 47.06 | 303 | P6 |
| `stress / stall_12bars_halfR / laterNominal` | 1 897.44 | 52.70 | 298 | P7 |
| `stress / stall_12bars_halfR / laterDoubleCosts` | 1 444.06 | 56.91 | 298 | P7 |
| `stress / stall_12bars_halfR / laterDelayedOneHour` | 1 863.90 | 46.55 | 296 | P7 |
| `originalCacheReference` | 521 977.08 | 51.30 | 843 | — |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P2` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="volume"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P3` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="trend"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P4` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="breakout"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P5` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=8; stagnation_r=0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P6` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=8; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P7` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=12; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P8` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="reverse"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10

### selection-validation-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 12.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `leaveOneAssetOut / BTCUSDT / opti_reference` | 315 715.06 | 54.12 | 767 | P1 |
| `leaveOneAssetOut / BTCUSDT / rank_breakout` | 319 041.14 | 51.55 | 772 | P2 |
| `leaveOneAssetOut / ETHUSDT / opti_reference` | 264 113.11 | 54.84 | 798 | P1 |
| `leaveOneAssetOut / ETHUSDT / rank_breakout` | 290 279.72 | 52.18 | 795 | P2 |
| `leaveOneAssetOut / XRPUSDT / opti_reference` | 206 098.61 | 46.24 | 786 | P1 |
| `leaveOneAssetOut / XRPUSDT / rank_breakout` | 233 503.61 | 46.28 | 782 | P2 |
| `leaveOneAssetOut / BNBUSDT / opti_reference` | 106 646.77 | 53.55 | 788 | P1 |
| `leaveOneAssetOut / BNBUSDT / rank_breakout` | 82 398.42 | 52.12 | 791 | P2 |
| `leaveOneAssetOut / SOLUSDT / opti_reference` | 375 870.26 | 49.60 | 785 | P1 |
| `leaveOneAssetOut / SOLUSDT / rank_breakout` | 304 081.18 | 49.71 | 790 | P2 |
| `halfRisk / opti_reference` | 35 496.92 | 35.81 | 843 | P1 |
| `halfRisk / rank_breakout` | 37 493.34 | 36.80 | 846 | P2 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P2` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="breakout"; risk1=0.01; risk4=0.02; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10

### exit-study-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 44.

Repères de période : end : 2026-11-04T12:00:00+00:00 ; split : 2024-11-01T00:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / opti_reference / before` | 139 800.89 | 51.30 | 566 | P1 |
| `results / opti_reference / later` | 1 866.86 | 49.02 | 277 | P1 |
| `results / opti_reference / full` | 521 977.08 | 51.30 | 843 | P1 |
| `results / channel_5_20 / before` | 11 263.32 | 47.80 | 672 | P2 |
| `results / channel_5_20 / later` | 2 142.23 | 47.22 | 310 | P2 |
| `results / channel_5_20 / full` | 48 257.24 | 47.80 | 982 | P2 |
| `results / channel_3_12 / before` | 8 121.42 | 38.43 | 743 | P3 |
| `results / channel_3_12 / later` | 1 056.15 | 44.61 | 357 | P3 |
| `results / channel_3_12 / full` | 17 154.95 | 44.61 | 1 100 | P3 |
| `results / tp_2R / before` | 6 674.69 | 40.36 | 862 | P4 |
| `results / tp_2R / later` | 1 144.01 | 50.03 | 434 | P4 |
| `results / tp_2R / full` | 15 271.83 | 50.03 | 1 296 | P4 |
| `results / tp_4R / before` | 14 795.10 | 35.55 | 726 | P5 |
| `results / tp_4R / later` | 1 110.36 | 50.33 | 345 | P5 |
| `results / tp_4R / full` | 32 855.77 | 50.33 | 1 071 | P5 |
| `results / tp_6R / before` | 18 059.42 | 36.35 | 657 | P6 |
| `results / tp_6R / later` | 1 318.84 | 49.10 | 315 | P6 |
| `results / tp_6R / full` | 47 634.89 | 49.10 | 972 | P6 |
| `results / partial_25pct_3R / before` | 82 483.26 | 46.90 | 566 | P7 |
| `results / partial_25pct_3R / later` | 1 508.15 | 47.76 | 277 | P7 |
| `results / partial_25pct_3R / full` | 248 794.27 | 47.76 | 843 | P7 |
| `results / partial_50pct_3R / before` | 43 130.62 | 41.79 | 566 | P8 |
| `results / partial_50pct_3R / later` | 1 170.97 | 46.41 | 277 | P8 |
| `results / partial_50pct_3R / full` | 101 009.60 | 46.41 | 843 | P8 |
| `results / breakeven_after_2R / before` | 82 572.35 | 48.66 | 582 | P9 |
| `results / breakeven_after_2R / later` | 1 787.71 | 49.02 | 278 | P9 |
| `results / breakeven_after_2R / full` | 295 231.44 | 49.02 | 860 | P9 |
| `results / lock_1R_after_3R / before` | 84 972.93 | 48.46 | 583 | P10 |
| `results / lock_1R_after_3R / later` | 1 811.75 | 49.02 | 281 | P10 |
| `results / lock_1R_after_3R / full` | 307 898.76 | 49.02 | 864 | P10 |
| `results / tighten_after_3R / before` | 26 074.46 | 41.40 | 610 | P11 |
| `results / tighten_after_3R / later` | 1 814.73 | 45.27 | 293 | P11 |
| `results / tighten_after_3R / full` | 94 636.36 | 45.27 | 903 | P11 |
| `results / portfolio_take_30pct / before` | 20 077.15 | 48.97 | 605 | P12 |
| `results / portfolio_take_30pct / later` | 2 021.84 | 49.02 | 287 | P12 |
| `results / portfolio_take_30pct / full` | 76 358.88 | 49.02 | 887 | P12 |
| `results / portfolio_arm30_giveback5 / before` | 27 789.85 | 44.22 | 584 | P13 |
| `results / portfolio_arm30_giveback5 / later` | 1 266.63 | 49.02 | 281 | P13 |
| `results / portfolio_arm30_giveback5 / full` | 107 152.79 | 49.02 | 861 | P13 |
| `results / combo_reference / before` | 38 566.53 | 48.20 | 1 043 | P14 |
| `results / combo_reference / later` | 1 720.55 | 44.02 | 579 | P14 |
| `results / combo_reference / full` | 132 710.97 | 48.40 | 1 622 | P14 |
| `stress / opti_reference / doubleCosts` | 1 443.08 | 53.17 | 277 | P1 |
| `stress / opti_reference / entryDelayedOneHour` | 1 620.46 | 46.64 | 280 | P1 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P2` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=20; trail4=5
- `P3` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=12; trail4=3
- `P4` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=2; trail1=40; trail4=10
- `P5` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=4; trail1=40; trail4=10
- `P6` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=6; trail1=40; trail4=10
- `P7` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.25; partial_r=3; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P8` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=3; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P9` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=2; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P10` : delay_hours=0; fee=0.0005; lock_floor=1; lock_trigger=3; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P11` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=3; tp_r=0.0; trail1=40; trail4=10
- `P12` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.3; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P13` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.3; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P14` : delay_hours=0; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=10; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.005; risk4=0.01; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10

### exit-study-reinforcement-2026-11-16.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 20.

Repères de période : end : 2026-11-04T12:00:00+00:00 ; split : 2024-11-01T00:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / opti_reference / before` | 139 800.89 | 51.30 | 566 | P1 |
| `results / opti_reference / later` | 1 866.86 | 49.02 | 277 | P1 |
| `results / opti_reference / full` | 521 977.08 | 51.30 | 843 | P1 |
| `results / h1_only_channel20 / before` | 50 456.95 | 48.42 | 602 | P2 |
| `results / h1_only_channel20 / later` | 1 769.42 | 48.71 | 288 | P2 |
| `results / h1_only_channel20 / full` | 178 558.90 | 48.71 | 890 | P2 |
| `results / h1_only_channel12 / before` | 35 609.72 | 48.26 | 628 | P3 |
| `results / h1_only_channel12 / later` | 1 696.60 | 48.53 | 299 | P3 |
| `results / h1_only_channel12 / full` | 120 830.83 | 48.53 | 927 | P3 |
| `results / h1_only_tp2R / before` | 35 754.50 | 44.86 | 680 | P4 |
| `results / h1_only_tp2R / later` | 1 761.40 | 50.54 | 317 | P4 |
| `results / h1_only_tp2R / full` | 125 955.70 | 50.54 | 997 | P4 |
| `results / h1_only_tp4R / before` | 45 639.03 | 46.98 | 633 | P5 |
| `results / h1_only_tp4R / later` | 1 900.01 | 49.88 | 301 | P5 |
| `results / h1_only_tp4R / full` | 173 429.08 | 49.88 | 934 | P5 |
| `results / h1_only_partial50_3R / before` | 79 411.17 | 48.44 | 566 | P6 |
| `results / h1_only_partial50_3R / later` | 1 600.37 | 50.54 | 277 | P6 |
| `results / h1_only_partial50_3R / full` | 254 174.31 | 50.54 | 843 | P6 |
| `stress / opti_reference / doubleCosts` | 1 443.08 | 53.17 | 277 | P1 |
| `stress / opti_reference / entryDelayedOneHour` | 1 620.46 | 46.64 | 280 | P1 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10
- `P2` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=20; trail4=10
- `P3` : delay_hours=0; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=12; trail4=10
- `P4` : delay_hours=0; exit_scope="1"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=2; trail1=40; trail4=10
- `P5` : delay_hours=0; exit_scope="1"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=4; trail1=40; trail4=10
- `P6` : delay_hours=0; exit_scope="1"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; max_leverage=5.0; max_same=3; partial_fraction=0.5; partial_r=3; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; risk1=0.01; risk4=0.02; slip=0.00025; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10

### annual-contributions-2026-11-16\results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 12.

Repères de période : start : 2019-11-16T00:00:00+00:00 ; endExclusive : 2026-11-16T00:00:00+00:00 ; Bornes enregistrées dans les résultats : 2019-11-16T00:00:00+00:00 à 2026-11-16T00:00:00+00:00 (endExclusive); 2020-01-01T00:00:00+00:00 à 2026-11-16T00:00:00+00:00 (endExclusive).

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / Tendance 4H / single` | 26 218.83 | 38.51 | 963 | P1 |
| `results / Tendance 4H / annual` | 47 904.51 | 38.51 | 963 | P1 |
| `results / Tendance 4H / annualStress` | 33 090.15 | 41.40 | 963 | P1 |
| `results / Tendance 4H / january2020Start` | 48 068.01 | 38.51 | 958 | P1 |
| `results / 4H + renfort 1H / single` | 120 850.79 | 51.24 | 1 755 | P2 |
| `results / 4H + renfort 1H / annual` | 178 939.46 | 51.24 | 1 755 | P2 |
| `results / 4H + renfort 1H / annualStress` | 101 199.42 | 54.38 | 1 755 | P2 |
| `results / 4H + renfort 1H / january2020Start` | 171 791.74 | 51.24 | 1 746 | P2 |
| `results / 4H + 1H optimise / single` | 580 815.22 | 51.18 | 845 | P3 |
| `results / 4H + 1H optimise / annual` | 743 484.77 | 51.18 | 845 | P3 |
| `results / 4H + 1H optimise / annualStress` | 490 256.65 | 49.51 | 845 | P3 |
| `results / 4H + 1H optimise / january2020Start` | 656 320.04 | 51.18 | 840 | P3 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=200; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=5; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0; risk4=0.01; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=200; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=10; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.005; risk4=0.01; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; short_scale=1.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### atr-regime-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 24.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; november : 2026-11-04T12:00:00+00:00 à fin des donnees.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / fixed_2 / selection` | 147 088.64 | 51.04 | 630 | P1 |
| `runs / fixed_2 / verification` | 2 374.00 | 48.79 | 305 | P1 |
| `runs / fixed_2 / verification_double` | 1 796.72 | 51.29 | 305 | P1 |
| `runs / fixed_2 / verification_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `runs / fixed_2 / full` | 698 375.80 | 51.04 | 935 | P1 |
| `runs / fixed_2 / november` | 537.64 | 14.77 | 10 | P1 |
| `runs / fixed_15 / selection` | 209 606.32 | 53.75 | 674 | P2 |
| `runs / fixed_15 / verification` | 2 707.01 | 54.13 | 329 | P2 |
| `runs / fixed_15 / verification_double` | 1 612.68 | 59.57 | 335 | P2 |
| `runs / fixed_15 / verification_delay` | 2 303.99 | 54.68 | 336 | P2 |
| `runs / fixed_15 / full` | 1 134 814.10 | 54.13 | 1 003 | P2 |
| `runs / fixed_15 / november` | 567.62 | 17.20 | 10 | P2 |
| `runs / fixed_25 / selection` | 91 240.02 | 40.81 | 597 | P3 |
| `runs / fixed_25 / verification` | 1 575.20 | 46.50 | 295 | P3 |
| `runs / fixed_25 / verification_double` | 1 266.88 | 49.90 | 295 | P3 |
| `runs / fixed_25 / verification_delay` | 2 014.41 | 40.11 | 286 | P3 |
| `runs / fixed_25 / full` | 287 442.81 | 46.50 | 892 | P3 |
| `runs / fixed_25 / november` | 518.78 | 13.29 | 10 | P3 |
| `runs / dynamic / selection` | 138 288.59 | 45.80 | 626 | P4 |
| `runs / dynamic / verification` | 1 524.10 | 49.40 | 312 | P4 |
| `runs / dynamic / verification_double` | 1 064.56 | 55.04 | 313 | P4 |
| `runs / dynamic / verification_delay` | 1 529.63 | 48.27 | 307 | P4 |
| `runs / dynamic / full` | 421 531.04 | 49.40 | 938 | P4 |
| `runs / dynamic / november` | 518.78 | 13.29 | 10 | P4 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : Stop fixe 2 ATR.
- `P2` : Stop fixe 1,5 ATR.
- `P3` : Stop fixe 2,5 ATR.
- `P4` : Par symbole et par unite 4H/1H: ATR14 / cloture de la bougie du signal compare a la mediane des 90 valeurs precedentes de ce ratio. Superieure: 2,5 ATR; sinon: 1,5 ATR. Egalite classee basse. Si historique insuffisant: 2 ATR, comptabilise.

### breadth-2026-12-08\02-runs.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 32.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `opti_v2 / selection` | 147 088.64 | 51.04 | 630 | P1 |
| `opti_v2 / verification` | 2 374.00 | 48.79 | 305 | P1 |
| `opti_v2 / verification_double` | 1 796.72 | 51.29 | 305 | P1 |
| `opti_v2 / verification_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `opti_v2 / full` | 698 375.80 | 51.04 | 935 | P1 |
| `opti_v2 / month` | 537.64 | 14.77 | 10 | P1 |
| `opti_v2 / train_2022` | 23 952.33 | 45.55 | 210 | P1 |
| `opti_v2 / test_2022` | 1 075.03 | 27.99 | 125 | P1 |
| `opti_v2 / train_2023` | 51 066.39 | 45.55 | 337 | P1 |
| `opti_v2 / test_2023` | 1 516.35 | 36.89 | 150 | P1 |
| `opti_v2 / train_2024` | 143 992.36 | 45.55 | 489 | P1 |
| `opti_v2 / test_2024` | 1 128.73 | 51.04 | 159 | P1 |
| `opti_v2 / train_2025` | 325 056.06 | 51.04 | 648 | P1 |
| `opti_v2 / test_2025` | 817.34 | 43.32 | 162 | P1 |
| `opti_v2 / train_2026` | 531 360.09 | 51.04 | 810 | P1 |
| `opti_v2 / test_2026` | 666.23 | 48.79 | 124 | P1 |
| `breadth / selection` | 13 540.00 | 56.85 | 510 | P1 |
| `breadth / verification` | 2 489.78 | 50.81 | 289 | P1 |
| `breadth / verification_double` | 1 912.37 | 53.40 | 289 | P1 |
| `breadth / verification_delay` | 2 051.21 | 48.04 | 289 | P1 |
| `breadth / full` | 67 423.13 | 56.85 | 799 | P1 |
| `breadth / month` | 573.67 | 14.77 | 7 | P1 |
| `breadth / train_2022` | 5 121.65 | 44.00 | 111 | P1 |
| `breadth / test_2022` | 959.71 | 27.92 | 115 | P1 |
| `breadth / train_2023` | 9 748.07 | 44.00 | 228 | P1 |
| `breadth / test_2023` | 904.65 | 48.85 | 142 | P1 |
| `breadth / train_2024` | 16 388.38 | 48.85 | 372 | P1 |
| `breadth / test_2024` | 912.92 | 56.85 | 156 | P1 |
| `breadth / train_2025` | 29 922.50 | 56.85 | 528 | P1 |
| `breadth / test_2025` | 927.52 | 43.32 | 154 | P1 |
| `breadth / train_2026` | 55 507.16 | 56.85 | 682 | P1 |
| `breadth / test_2026` | 615.72 | 50.81 | 116 | P1 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### capital-target-2026-11-16\results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 25.

Repères de période : start : 2019-11-16T00:00:00+00:00 ; endExclusive : 2026-11-16T00:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / 500_500_base` | 743 484.77 | 51.18 | 845 | — |
| `results / 500_500_stress` | 490 256.65 | 49.51 | 845 | — |
| `results / 675_675_base` | 1 003 704.44 | 51.18 | 845 | — |
| `results / 675_675_stress` | 580 633.12 | 48.56 | 845 | — |
| `results / 700_700_base` | 1 040 878.68 | 51.18 | 845 | — |
| `results / 700_700_stress` | 595 300.43 | 48.44 | 845 | — |
| `results / 750_500_base` | 1 033 892.38 | 51.18 | 845 | — |
| `results / 750_500_stress` | 589 810.97 | 48.48 | 845 | — |
| `results / 500_1500_base` | 1 068 823.87 | 51.18 | 845 | — |
| `results / 500_1500_stress` | 617 539.88 | 48.29 | 845 | — |
| `results / 1000_500_base` | 1 324 299.99 | 51.18 | 845 | — |
| `results / 1000_500_stress` | 699 580.31 | 47.62 | 845 | — |
| `results / 1000_1000_base` | 1 486 969.54 | 51.18 | 845 | — |
| `results / 1000_1000_stress` | 759 792.39 | 47.24 | 845 | — |
| `results / 1500_1500_base` | 2 230 454.31 | 51.18 | 845 | — |
| `results / 1500_1500_stress` | 984 459.29 | 45.96 | 845 | — |
| `results / 2000_2000_base` | 2 973 939.07 | 51.18 | 845 | — |
| `results / 2000_2000_stress` | 1 187 305.69 | 45.51 | 845 | — |
| `results / 1250_1250_stress` | 881 593.98 | 46.63 | 845 | — |
| `results / 1625_1625_stress` | 1 036 260.19 | 45.66 | 845 | — |
| `results / 1425_1425_stress` | 954 746.90 | 46.13 | 845 | — |
| `results / 1525_1525_stress` | 994 454.34 | 45.90 | 845 | — |
| `results / 1575_1575_stress` | 1 015 318.68 | 45.77 | 845 | — |
| `results / 1550_1550_stress` | 1 004 853.56 | 45.83 | 845 | — |
| `results / 1550_1550_base` | 2 304 802.78 | 51.18 | 845 | — |

Paramètres individuels : non retrouvés automatiquement.


### entry-atr-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 30.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; november : 2026-11-04T12:00:00+00:00 à fin des donnees.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference / selection` | 147 088.64 | 51.04 | 630 | P1 |
| `runs / reference / verification` | 2 374.00 | 48.79 | 305 | P1 |
| `runs / reference / verification_double` | 1 796.72 | 51.29 | 305 | P1 |
| `runs / reference / verification_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `runs / reference / full` | 698 375.80 | 51.04 | 935 | P1 |
| `runs / reference / november` | 537.64 | 14.77 | 10 | P1 |
| `runs / atr4_15_atr1_2 / selection` | 187 199.54 | 53.28 | 656 | P2 |
| `runs / atr4_15_atr1_2 / verification` | 2 435.38 | 53.99 | 324 | P2 |
| `runs / atr4_15_atr1_2 / verification_double` | 1 584.03 | 58.78 | 327 | P2 |
| `runs / atr4_15_atr1_2 / verification_delay` | 2 018.14 | 52.98 | 328 | P2 |
| `runs / atr4_15_atr1_2 / full` | 911 803.19 | 53.99 | 980 | P2 |
| `runs / atr4_15_atr1_2 / november` | 567.62 | 17.20 | 10 | P2 |
| `runs / atr4_2_atr1_15 / selection` | 181 604.93 | 51.64 | 651 | P3 |
| `runs / atr4_2_atr1_15 / verification` | 2 514.54 | 48.96 | 310 | P3 |
| `runs / atr4_2_atr1_15 / verification_double` | 1 776.06 | 51.90 | 312 | P3 |
| `runs / atr4_2_atr1_15 / verification_delay` | 2 663.47 | 45.75 | 313 | P3 |
| `runs / atr4_2_atr1_15 / full` | 913 306.93 | 51.64 | 961 | P3 |
| `runs / atr4_2_atr1_15 / november` | 537.64 | 14.77 | 10 | P3 |
| `runs / atr_both_15 / selection` | 209 606.32 | 53.75 | 674 | P4 |
| `runs / atr_both_15 / verification` | 2 707.01 | 54.13 | 329 | P4 |
| `runs / atr_both_15 / verification_double` | 1 612.68 | 59.57 | 335 | P4 |
| `runs / atr_both_15 / verification_delay` | 2 303.99 | 54.68 | 336 | P4 |
| `runs / atr_both_15 / full` | 1 134 814.10 | 54.13 | 1 003 | P4 |
| `runs / atr_both_15 / november` | 567.62 | 17.20 | 10 | P4 |
| `runs / distance / selection` | 147 088.64 | 51.04 | 630 | P5 |
| `runs / distance / verification` | 2 374.00 | 48.79 | 305 | P5 |
| `runs / distance / verification_double` | 1 796.72 | 51.29 | 305 | P5 |
| `runs / distance / verification_delay` | 1 882.52 | 42.21 | 273 | P5 |
| `runs / distance / full` | 698 375.80 | 51.04 | 935 | P5 |
| `runs / distance / november` | 537.64 | 14.77 | 10 | P5 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : Optimise 2 ATR aux deux unites; demi-place 1H; risque 2% / 1%.
- `P2` : Stop initial 1,5 ATR en 4H et 2 ATR en 1H.
- `P3` : Stop initial 2 ATR en 4H et 1,5 ATR en 1H.
- `P4` : Controle: 1,5 ATR aux deux unites.
- `P5` : Refuser une entree si prix horaire d ouverture plus glissement simule s eloigne dans le sens defavorable de plus de 0,25 ATR du prix de cloture du signal; ATR14 de l unite et timestamp du signal, meme si entree retardee. Deplacement favorable toujours autorise. Stops preexistants geres en premier.

### equity-intraday-2026-11-16\equity-results.json

Source locale sous `research\results` ; unité des capitaux : USD.
Résultats enregistrés dans cet index : 60.

Repères de période : selection : 2010-01-01 à 2019-01-01 ; comparison : 2019-11-05 à 2026-11-13 ; Bornes enregistrées dans les résultats : 2010-01-01 à 2018-12-31 (lastSession); 2019-11-05 à 2026-07-16 (lastSession); 2019-11-05 à 2026-11-12 (lastSession); 2022-01-01 à 2026-11-12 (lastSession); 2024-01-01 à 2026-11-12 (lastSession); 2025-01-01 à 2026-11-12 (lastSession); 2026-01-01 à 2026-11-12 (lastSession).

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `training / top5_filter0_gross1` | 1 308.14 | 29.99 | — | P1 |
| `training / top5_filter0_gross2` | 1 356.91 | 53.75 | — | P2 |
| `training / top5_filter0_gross3` | 883.75 | 73.84 | — | P3 |
| `training / top5_filter1_gross1` | 1 257.39 | 26.42 | — | P4 |
| `training / top5_filter1_gross2` | 1 516.37 | 47.41 | — | P5 |
| `training / top5_filter1_gross3` | 1 297.49 | 66.04 | — | P6 |
| `training / top10_filter0_gross1` | 1 000.16 | 33.61 | — | P7 |
| `training / top10_filter0_gross2` | 829.82 | 59.90 | — | P8 |
| `training / top10_filter0_gross3` | 450.14 | 78.00 | — | P9 |
| `training / top10_filter1_gross1` | 944.18 | 29.41 | — | P10 |
| `training / top10_filter1_gross2` | 882.58 | 54.14 | — | P11 |
| `training / top10_filter1_gross3` | 600.38 | 72.44 | — | P12 |
| `full / top5_filter0_gross1` | 1 255.40 | 41.36 | — | P1 |
| `full / top5_filter0_gross2` | 799.16 | 70.83 | — | P2 |
| `full / top5_filter0_gross3` | 293.34 | 89.50 | — | P3 |
| `full / top5_filter1_gross1` | 484.18 | 46.07 | — | P4 |
| `full / top5_filter1_gross2` | 162.86 | 80.51 | — | P5 |
| `full / top5_filter1_gross3` | 52.06 | 95.12 | — | P6 |
| `full / top10_filter0_gross1` | 1 543.33 | 47.54 | — | P7 |
| `full / top10_filter0_gross2` | 1 437.74 | 77.47 | — | P8 |
| `full / top10_filter0_gross3` | 1 403.36 | 78.53 | — | P9 |
| `full / top10_filter1_gross1` | 554.49 | 49.11 | — | P10 |
| `full / top10_filter1_gross2` | 246.80 | 78.75 | — | P11 |
| `full / top10_filter1_gross3` | 181.13 | 88.40 | — | P12 |
| `extras / top5_filter1_gross2 / 200 / nominal` | 66.42 | 80.16 | — | P5 |
| `extras / top5_filter1_gross2 / 200 / double_costs` | 59.52 | 81.19 | — | P13 |
| `extras / top5_filter1_gross2 / 200 / min_fee_1usd` | 9.78 | 96.77 | — | P14 |
| `extras / top5_filter1_gross2 / 200 / double_borrow` | 46.08 | 83.26 | — | P15 |
| `extras / top5_filter1_gross2 / 200 / delay1` | 70.69 | 78.46 | — | P16 |
| `extras / top5_filter1_gross2 / 200 / corporate_delay3` | 66.42 | 80.16 | — | P17 |
| `extras / top5_filter1_gross2 / 200 / combined` | 7.40 | 97.62 | — | P18 |
| `extras / top5_filter1_gross2 / 500 / nominal` | 162.86 | 80.51 | — | P5 |
| `extras / top5_filter1_gross2 / 500 / double_costs` | 147.62 | 81.45 | — | P13 |
| `extras / top5_filter1_gross2 / 500 / min_fee_1usd` | 7.43 | 98.71 | — | P14 |
| `extras / top5_filter1_gross2 / 500 / double_borrow` | 112.88 | 83.52 | — | P15 |
| `extras / top5_filter1_gross2 / 500 / delay1` | 172.60 | 78.96 | — | P16 |
| `extras / top5_filter1_gross2 / 500 / corporate_delay3` | 162.86 | 80.51 | — | P17 |
| `extras / top5_filter1_gross2 / 500 / combined` | 10.12 | 98.39 | — | P18 |
| `extras / top5_filter1_gross2 / freshStarts / 2022` | 298.11 | 74.19 | — | P5 |
| `extras / top5_filter1_gross2 / freshStarts / 2024` | 427.51 | 74.19 | — | P5 |
| `extras / top5_filter1_gross2 / freshStarts / 2025` | 213.15 | 73.68 | — | P5 |
| `extras / top5_filter1_gross2 / freshStarts / 2026` | 314.59 | 72.86 | — | P5 |
| `extras / top10_filter0_gross1 / 200 / nominal` | 627.54 | 47.81 | — | P7 |
| `extras / top10_filter0_gross1 / 200 / double_costs` | 607.77 | 47.82 | — | P19 |
| `extras / top10_filter0_gross1 / 200 / min_fee_1usd` | 44.11 | 77.94 | — | P20 |
| `extras / top10_filter0_gross1 / 200 / double_borrow` | 627.54 | 47.81 | — | P21 |
| `extras / top10_filter0_gross1 / 200 / delay1` | 554.81 | 49.25 | — | P22 |
| `extras / top10_filter0_gross1 / 200 / corporate_delay3` | 624.80 | 47.81 | — | P23 |
| `extras / top10_filter0_gross1 / 200 / combined` | 44.50 | 79.01 | — | P24 |
| `extras / top10_filter0_gross1 / 500 / nominal` | 1 543.33 | 47.54 | — | P7 |
| `extras / top10_filter0_gross1 / 500 / double_costs` | 1 469.28 | 47.65 | — | P19 |
| `extras / top10_filter0_gross1 / 500 / min_fee_1usd` | 37.18 | 93.59 | — | P20 |
| `extras / top10_filter0_gross1 / 500 / double_borrow` | 1 543.33 | 47.54 | — | P21 |
| `extras / top10_filter0_gross1 / 500 / delay1` | 1 389.72 | 49.20 | — | P22 |
| `extras / top10_filter0_gross1 / 500 / corporate_delay3` | 1 538.71 | 47.54 | — | P23 |
| `extras / top10_filter0_gross1 / 500 / combined` | 44.95 | 91.96 | — | P24 |
| `extras / top10_filter0_gross1 / freshStarts / 2022` | 1 221.45 | 47.58 | — | P7 |
| `extras / top10_filter0_gross1 / freshStarts / 2024` | 1 009.90 | 47.58 | — | P7 |
| `extras / top10_filter0_gross1 / freshStarts / 2025` | 786.74 | 47.77 | — | P7 |
| `extras / top10_filter0_gross1 / freshStarts / 2026` | 685.49 | 47.81 | — | P7 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=1.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P2` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=2.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P3` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=3.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P4` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=1.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P5` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=2.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P6` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=3.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P7` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=1.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P8` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=2.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P9` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=3.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P10` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=1.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P11` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=2.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P12` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=3.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P13` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.001; leverage=2.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.0005; stop_atr=3.0; top=5
- `P14` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=2.0; market_filter=true; minimum_fee=1; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P15` : borrow_apr=0.16; corporate_delay=0; delay=0; fee=0.0005; leverage=2.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P16` : borrow_apr=0.08; corporate_delay=0; delay=1; fee=0.0005; leverage=2.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P17` : borrow_apr=0.08; corporate_delay=3; delay=0; fee=0.0005; leverage=2.0; market_filter=true; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=5
- `P18` : borrow_apr=0.16; corporate_delay=3; delay=1; fee=0.001; leverage=2.0; market_filter=true; minimum_fee=1; minimum_order=5.0; slip=0.0005; stop_atr=3.0; top=5
- `P19` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.001; leverage=1.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.0005; stop_atr=3.0; top=10
- `P20` : borrow_apr=0.08; corporate_delay=0; delay=0; fee=0.0005; leverage=1.0; market_filter=false; minimum_fee=1; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P21` : borrow_apr=0.16; corporate_delay=0; delay=0; fee=0.0005; leverage=1.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P22` : borrow_apr=0.08; corporate_delay=0; delay=1; fee=0.0005; leverage=1.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P23` : borrow_apr=0.08; corporate_delay=3; delay=0; fee=0.0005; leverage=1.0; market_filter=false; minimum_fee=0.0; minimum_order=5.0; slip=0.00025; stop_atr=3.0; top=10
- `P24` : borrow_apr=0.16; corporate_delay=3; delay=1; fee=0.001; leverage=1.0; market_filter=false; minimum_fee=1; minimum_order=5.0; slip=0.0005; stop_atr=3.0; top=10

### equity-intraday-2026-11-16\intraday-results.json

Source locale sous `research\results` ; unité des capitaux : USD.
Résultats enregistrés dans cet index : 82.

Repères de période : Bornes enregistrées dans les résultats : 2024-11-18 à 2026-01-01 (endExclusive); 2024-11-18 à 2026-11-14 (endExclusive); 2026-01-01 à 2026-11-14 (endExclusive).

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `training / first_hour_SPY_gross1` | 344.60 | 31.78 | 275 | P1 |
| `training / first_hour_SPY_gross2` | 271.44 | 46.81 | 275 | P2 |
| `training / first_hour_SPY_gross3` | 176.33 | 65.79 | 275 | P3 |
| `training / first_hour_QQQ_gross1` | 387.43 | 26.78 | 275 | P4 |
| `training / first_hour_QQQ_gross2` | 320.56 | 38.49 | 275 | P5 |
| `training / first_hour_QQQ_gross3` | 231.34 | 56.68 | 275 | P6 |
| `training / first_hour_SPY-QQQ_gross1` | 365.83 | 27.57 | 550 | P7 |
| `training / first_hour_SPY-QQQ_gross2` | 295.55 | 42.11 | 550 | P8 |
| `training / first_hour_SPY-QQQ_gross3` | 203.20 | 60.58 | 550 | P9 |
| `training / opening_range_SPY_gross1` | 361.67 | 27.70 | 240 | P10 |
| `training / opening_range_SPY_gross2` | 289.51 | 42.14 | 240 | P11 |
| `training / opening_range_SPY_gross3` | 199.01 | 60.26 | 240 | P12 |
| `training / opening_range_QQQ_gross1` | 367.36 | 26.60 | 224 | P13 |
| `training / opening_range_QQQ_gross2` | 324.22 | 35.17 | 224 | P14 |
| `training / opening_range_QQQ_gross3` | 226.12 | 54.80 | 224 | P15 |
| `training / opening_range_SPY-QQQ_gross1` | 364.59 | 27.11 | 464 | P16 |
| `training / opening_range_SPY-QQQ_gross2` | 306.51 | 38.73 | 464 | P17 |
| `training / opening_range_SPY-QQQ_gross3` | 212.41 | 57.56 | 464 | P18 |
| `full / first_hour_SPY_gross1` | 227.85 | 54.68 | 493 | P1 |
| `full / first_hour_SPY_gross2` | 131.68 | 73.96 | 493 | P2 |
| `full / first_hour_SPY_gross3` | 54.38 | 89.30 | 493 | P3 |
| `full / first_hour_QQQ_gross1` | 280.46 | 46.73 | 493 | P4 |
| `full / first_hour_QQQ_gross2` | 193.24 | 62.69 | 493 | P5 |
| `full / first_hour_QQQ_gross3` | 98.49 | 81.52 | 493 | P6 |
| `full / first_hour_SPY-QQQ_gross1` | 253.17 | 49.63 | 986 | P7 |
| `full / first_hour_SPY-QQQ_gross2` | 159.97 | 68.36 | 986 | P8 |
| `full / first_hour_SPY-QQQ_gross3` | 73.82 | 85.47 | 986 | P9 |
| `full / opening_range_SPY_gross1` | 264.85 | 47.03 | 418 | P10 |
| `full / opening_range_SPY_gross2` | 178.58 | 64.28 | 418 | P11 |
| `full / opening_range_SPY_gross3` | 85.54 | 82.89 | 418 | P12 |
| `full / opening_range_QQQ_gross1` | 293.34 | 41.40 | 390 | P13 |
| `full / opening_range_QQQ_gross2` | 241.95 | 51.63 | 390 | P14 |
| `full / opening_range_QQQ_gross3` | 130.27 | 73.96 | 390 | P15 |
| `full / opening_range_SPY-QQQ_gross1` | 278.83 | 44.23 | 808 | P16 |
| `full / opening_range_SPY-QQQ_gross2` | 208.01 | 58.40 | 808 | P17 |
| `full / opening_range_SPY-QQQ_gross3` | 105.80 | 78.84 | 808 | P18 |
| `later / first_hour_SPY_gross1` | 330.60 | 33.97 | 218 | P1 |
| `later / first_hour_SPY_gross2` | 242.55 | 51.59 | 218 | P2 |
| `later / first_hour_SPY_gross3` | 154.20 | 69.29 | 218 | P3 |
| `later / first_hour_QQQ_gross1` | 361.94 | 27.92 | 218 | P4 |
| `later / first_hour_QQQ_gross2` | 301.41 | 40.19 | 218 | P5 |
| `later / first_hour_QQQ_gross3` | 212.86 | 58.33 | 218 | P6 |
| `later / first_hour_SPY-QQQ_gross1` | 346.03 | 30.99 | 436 | P7 |
| `later / first_hour_SPY-QQQ_gross2` | 270.63 | 46.04 | 436 | P8 |
| `later / first_hour_SPY-QQQ_gross3` | 181.64 | 63.90 | 436 | P9 |
| `later / opening_range_SPY_gross1` | 366.14 | 26.77 | 178 | P10 |
| `later / opening_range_SPY_gross2` | 308.41 | 38.32 | 178 | P11 |
| `later / opening_range_SPY_gross3` | 214.92 | 57.02 | 178 | P12 |
| `later / opening_range_QQQ_gross1` | 399.25 | 20.22 | 166 | P13 |
| `later / opening_range_QQQ_gross2` | 373.12 | 25.44 | 166 | P14 |
| `later / opening_range_QQQ_gross3` | 288.06 | 42.49 | 166 | P15 |
| `later / opening_range_SPY-QQQ_gross1` | 382.39 | 23.54 | 344 | P16 |
| `later / opening_range_SPY-QQQ_gross2` | 339.33 | 32.15 | 344 | P17 |
| `later / opening_range_SPY-QQQ_gross3` | 249.06 | 50.21 | 344 | P18 |
| `extras / first_hour_QQQ_gross1 / 200 / nominal` | 112.18 | 46.73 | 493 | P4 |
| `extras / first_hour_QQQ_gross1 / 200 / gross_no_costs` | 227.50 | 9.13 | 493 | P19 |
| `extras / first_hour_QQQ_gross1 / 200 / lower_costs` | 197.44 | 17.68 | 493 | P20 |
| `extras / first_hour_QQQ_gross1 / 200 / double_costs` | 55.54 | 72.30 | 493 | P21 |
| `extras / first_hour_QQQ_gross1 / 200 / min_fee1` | 4.47 | 97.77 | 98 | P22 |
| `extras / first_hour_QQQ_gross1 / 200 / delay1` | 123.74 | 41.60 | 451 | P23 |
| `extras / first_hour_QQQ_gross1 / 200 / combined` | 5.75 | 97.12 | 95 | P24 |
| `extras / first_hour_QQQ_gross1 / 500 / nominal` | 280.46 | 46.73 | 493 | P4 |
| `extras / first_hour_QQQ_gross1 / 500 / gross_no_costs` | 568.74 | 9.13 | 493 | P19 |
| `extras / first_hour_QQQ_gross1 / 500 / lower_costs` | 493.61 | 17.68 | 493 | P20 |
| `extras / first_hour_QQQ_gross1 / 500 / double_costs` | 138.85 | 72.30 | 493 | P21 |
| `extras / first_hour_QQQ_gross1 / 500 / min_fee1` | 4.91 | 99.02 | 257 | P22 |
| `extras / first_hour_QQQ_gross1 / 500 / delay1` | 309.35 | 41.60 | 451 | P23 |
| `extras / first_hour_QQQ_gross1 / 500 / combined` | 4.44 | 99.11 | 241 | P24 |
| `extras / opening_range_QQQ_gross1 / 200 / nominal` | 117.34 | 41.40 | 390 | P13 |
| `extras / opening_range_QQQ_gross1 / 200 / gross_no_costs` | 196.44 | 11.45 | 390 | P25 |
| `extras / opening_range_QQQ_gross1 / 200 / lower_costs` | 177.09 | 17.39 | 390 | P26 |
| `extras / opening_range_QQQ_gross1 / 200 / double_costs` | 70.62 | 64.69 | 390 | P27 |
| `extras / opening_range_QQQ_gross1 / 200 / min_fee1` | 4.42 | 97.79 | 98 | P28 |
| `extras / opening_range_QQQ_gross1 / 200 / delay1` | 120.97 | 39.59 | 365 | P29 |
| `extras / opening_range_QQQ_gross1 / 200 / combined` | 4.84 | 97.58 | 96 | P30 |
| `extras / opening_range_QQQ_gross1 / 500 / nominal` | 293.34 | 41.40 | 390 | P13 |
| `extras / opening_range_QQQ_gross1 / 500 / gross_no_costs` | 491.10 | 11.45 | 390 | P25 |
| `extras / opening_range_QQQ_gross1 / 500 / lower_costs` | 442.72 | 17.39 | 390 | P26 |
| `extras / opening_range_QQQ_gross1 / 500 / double_costs` | 176.55 | 64.69 | 390 | P27 |
| `extras / opening_range_QQQ_gross1 / 500 / min_fee1` | 5.74 | 98.85 | 236 | P28 |
| `extras / opening_range_QQQ_gross1 / 500 / delay1` | 302.42 | 39.59 | 365 | P29 |
| `extras / opening_range_QQQ_gross1 / 500 / combined` | 5.83 | 98.83 | 225 | P30 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : delay=0; family="first_hour"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY"]
- `P2` : delay=0; family="first_hour"; fee=0.0005; leverage=2.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY"]
- `P3` : delay=0; family="first_hour"; fee=0.0005; leverage=3.0; minimum_fee=0.0; risk=0.02; slip=0.00025; symbols=["SPY"]
- `P4` : delay=0; family="first_hour"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P5` : delay=0; family="first_hour"; fee=0.0005; leverage=2.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P6` : delay=0; family="first_hour"; fee=0.0005; leverage=3.0; minimum_fee=0.0; risk=0.02; slip=0.00025; symbols=["QQQ"]
- `P7` : delay=0; family="first_hour"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY","QQQ"]
- `P8` : delay=0; family="first_hour"; fee=0.0005; leverage=2.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY","QQQ"]
- `P9` : delay=0; family="first_hour"; fee=0.0005; leverage=3.0; minimum_fee=0.0; risk=0.02; slip=0.00025; symbols=["SPY","QQQ"]
- `P10` : delay=0; family="opening_range"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY"]
- `P11` : delay=0; family="opening_range"; fee=0.0005; leverage=2.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY"]
- `P12` : delay=0; family="opening_range"; fee=0.0005; leverage=3.0; minimum_fee=0.0; risk=0.02; slip=0.00025; symbols=["SPY"]
- `P13` : delay=0; family="opening_range"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P14` : delay=0; family="opening_range"; fee=0.0005; leverage=2.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P15` : delay=0; family="opening_range"; fee=0.0005; leverage=3.0; minimum_fee=0.0; risk=0.02; slip=0.00025; symbols=["QQQ"]
- `P16` : delay=0; family="opening_range"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY","QQQ"]
- `P17` : delay=0; family="opening_range"; fee=0.0005; leverage=2.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["SPY","QQQ"]
- `P18` : delay=0; family="opening_range"; fee=0.0005; leverage=3.0; minimum_fee=0.0; risk=0.02; slip=0.00025; symbols=["SPY","QQQ"]
- `P19` : delay=0; family="first_hour"; fee=0; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0; symbols=["QQQ"]
- `P20` : delay=0; family="first_hour"; fee=5e-05; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.0001; symbols=["QQQ"]
- `P21` : delay=0; family="first_hour"; fee=0.001; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.0005; symbols=["QQQ"]
- `P22` : delay=0; family="first_hour"; fee=0.0005; leverage=1.0; minimum_fee=1; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P23` : delay=1; family="first_hour"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P24` : delay=1; family="first_hour"; fee=0.001; leverage=1.0; minimum_fee=1; risk=0.01; slip=0.0005; symbols=["QQQ"]
- `P25` : delay=0; family="opening_range"; fee=0; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0; symbols=["QQQ"]
- `P26` : delay=0; family="opening_range"; fee=5e-05; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.0001; symbols=["QQQ"]
- `P27` : delay=0; family="opening_range"; fee=0.001; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.0005; symbols=["QQQ"]
- `P28` : delay=0; family="opening_range"; fee=0.0005; leverage=1.0; minimum_fee=1; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P29` : delay=1; family="opening_range"; fee=0.0005; leverage=1.0; minimum_fee=0.0; risk=0.01; slip=0.00025; symbols=["QQQ"]
- `P30` : delay=1; family="opening_range"; fee=0.001; leverage=1.0; minimum_fee=1; risk=0.01; slip=0.0005; symbols=["QQQ"]

### mean-reversion-2026-12-07\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 76.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `reference / selection` | 147 088.64 | 48.43 | — | — |
| `reference / verification` | 2 374.00 | 48.17 | — | — |
| `reference / verification_double` | 1 796.72 | 50.33 | — | — |
| `reference / full` | 698 375.80 | 48.43 | — | — |
| `variants / fade_k2_q90_h1 / selection` | 515.88 | 8.85 | — | P1 |
| `variants / fade_k2_q90_h1 / verification` | 437.79 | 13.59 | — | P1 |
| `variants / fade_k2_q90_h1 / verification_double` | 433.55 | 14.40 | — | P1 |
| `variants / fade_k2_q90_h1 / full` | 451.69 | 13.59 | — | P1 |
| `variants / fade_k2_q90_h1 / sleeve / selection` | 40 886.55 | 39.85 | — | P1 |
| `variants / fade_k2_q90_h1 / sleeve / verification` | 1 716.96 | 36.75 | — | P1 |
| `variants / fade_k2_q90_h1 / sleeve / verification_double` | 1 408.08 | 38.52 | — | P1 |
| `variants / fade_k2_q90_h1 / sleeve / full` | 139 549.13 | 39.85 | — | P1 |
| `variants / fade_k2_q90_h3 / selection` | 460.64 | 16.33 | — | P2 |
| `variants / fade_k2_q90_h3 / verification` | 422.27 | 16.67 | — | P2 |
| `variants / fade_k2_q90_h3 / verification_double` | 418.17 | 17.46 | — | P2 |
| `variants / fade_k2_q90_h3 / full` | 389.03 | 22.19 | — | P2 |
| `variants / fade_k2_q90_h3 / sleeve / selection` | 39 787.48 | 40.31 | — | P2 |
| `variants / fade_k2_q90_h3 / sleeve / verification` | 1 698.19 | 36.76 | — | P2 |
| `variants / fade_k2_q90_h3 / sleeve / verification_double` | 1 392.62 | 38.52 | — | P2 |
| `variants / fade_k2_q90_h3 / sleeve / full` | 134 314.87 | 40.31 | — | P2 |
| `variants / fade_k2_q95_h1 / selection` | 575.83 | 3.65 | — | P3 |
| `variants / fade_k2_q95_h1 / verification` | 489.74 | 3.18 | — | P3 |
| `variants / fade_k2_q95_h1 / verification_double` | 488.68 | 3.30 | — | P3 |
| `variants / fade_k2_q95_h1 / full` | 564.02 | 3.65 | — | P3 |
| `variants / fade_k2_q95_h1 / sleeve / selection` | 41 797.69 | 39.96 | — | P3 |
| `variants / fade_k2_q95_h1 / sleeve / verification` | 1 763.53 | 36.56 | — | P3 |
| `variants / fade_k2_q95_h1 / sleeve / verification_double` | 1 449.04 | 38.32 | — | P3 |
| `variants / fade_k2_q95_h1 / sleeve / full` | 146 528.58 | 39.96 | — | P3 |
| `variants / fade_k2_q95_h3 / selection` | 506.78 | 12.96 | — | P4 |
| `variants / fade_k2_q95_h3 / verification` | 485.17 | 3.82 | — | P4 |
| `variants / fade_k2_q95_h3 / verification_double` | 484.13 | 3.96 | — | P4 |
| `variants / fade_k2_q95_h3 / full` | 491.75 | 12.96 | — | P4 |
| `variants / fade_k2_q95_h3 / sleeve / selection` | 40 441.57 | 40.25 | — | P4 |
| `variants / fade_k2_q95_h3 / sleeve / verification` | 1 759.34 | 36.57 | — | P4 |
| `variants / fade_k2_q95_h3 / sleeve / verification_double` | 1 445.62 | 38.33 | — | P4 |
| `variants / fade_k2_q95_h3 / sleeve / full` | 141 438.30 | 40.25 | — | P4 |
| `variants / fade_k3_q90_h1 / selection` | 550.95 | 4.42 | — | P5 |
| `variants / fade_k3_q90_h1 / verification` | 449.85 | 10.13 | — | P5 |
| `variants / fade_k3_q90_h1 / verification_double` | 447.02 | 10.66 | — | P5 |
| `variants / fade_k3_q90_h1 / full` | 495.69 | 10.13 | — | P5 |
| `variants / fade_k3_q90_h1 / sleeve / selection` | 41 483.41 | 40.14 | — | P5 |
| `variants / fade_k3_q90_h1 / sleeve / verification` | 1 730.55 | 36.77 | — | P5 |
| `variants / fade_k3_q90_h1 / sleeve / verification_double` | 1 420.49 | 38.53 | — | P5 |
| `variants / fade_k3_q90_h1 / sleeve / full` | 142 699.56 | 40.14 | — | P5 |
| `variants / fade_k3_q90_h3 / selection` | 466.24 | 16.01 | — | P6 |
| `variants / fade_k3_q90_h3 / verification` | 440.90 | 11.82 | — | P6 |
| `variants / fade_k3_q90_h3 / verification_double` | 438.11 | 12.38 | — | P6 |
| `variants / fade_k3_q90_h3 / full` | 411.13 | 17.77 | — | P6 |
| `variants / fade_k3_q90_h3 / sleeve / selection` | 39 616.48 | 40.34 | — | P6 |
| `variants / fade_k3_q90_h3 / sleeve / verification` | 1 720.64 | 36.73 | — | P6 |
| `variants / fade_k3_q90_h3 / sleeve / verification_double` | 1 412.29 | 38.50 | — | P6 |
| `variants / fade_k3_q90_h3 / sleeve / full` | 135 496.56 | 40.34 | — | P6 |
| `variants / fade_k3_q95_h1 / selection` | 590.04 | 2.66 | — | P7 |
| `variants / fade_k3_q95_h1 / verification` | 488.47 | 2.98 | — | P7 |
| `variants / fade_k3_q95_h1 / verification_double` | 487.76 | 3.05 | — | P7 |
| `variants / fade_k3_q95_h1 / full` | 576.44 | 2.98 | — | P7 |
| `variants / fade_k3_q95_h1 / sleeve / selection` | 42 082.61 | 40.12 | — | P7 |
| `variants / fade_k3_q95_h1 / sleeve / verification` | 1 762.42 | 36.57 | — | P7 |
| `variants / fade_k3_q95_h1 / sleeve / verification_double` | 1 448.44 | 38.33 | — | P7 |
| `variants / fade_k3_q95_h1 / sleeve / full` | 147 434.71 | 40.12 | — | P7 |
| `variants / fade_k3_q95_h3 / selection` | 508.85 | 11.11 | — | P8 |
| `variants / fade_k3_q95_h3 / verification` | 489.39 | 2.98 | — | P8 |
| `variants / fade_k3_q95_h3 / verification_double` | 488.68 | 3.05 | — | P8 |
| `variants / fade_k3_q95_h3 / full` | 498.06 | 11.11 | — | P8 |
| `variants / fade_k3_q95_h3 / sleeve / selection` | 40 350.54 | 40.32 | — | P8 |
| `variants / fade_k3_q95_h3 / sleeve / verification` | 1 763.31 | 36.54 | — | P8 |
| `variants / fade_k3_q95_h3 / sleeve / verification_double` | 1 449.17 | 38.30 | — | P8 |
| `variants / fade_k3_q95_h3 / sleeve / full` | 141 437.72 | 40.32 | — | P8 |
| `variants / control_no_funding_k2_h3 / selection` | 221.07 | 60.56 | — | P9 |
| `variants / control_no_funding_k2_h3 / verification` | 317.37 | 36.80 | — | P9 |
| `variants / control_no_funding_k2_h3 / verification_double` | 291.62 | 41.87 | — | P9 |
| `variants / control_no_funding_k2_h3 / full` | 140.71 | 73.00 | — | P9 |
| `variants / control_no_funding_k2_h3 / sleeve / selection` | 34 189.19 | 41.64 | — | P9 |
| `variants / control_no_funding_k2_h3 / sleeve / verification` | 1 645.70 | 35.52 | — | P9 |
| `variants / control_no_funding_k2_h3 / sleeve / verification_double` | 1 322.67 | 37.45 | — | P9 |
| `variants / control_no_funding_k2_h3 / sleeve / full` | 111 691.06 | 41.64 | — | P9 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : fee=0.0005; hold_days=1; k=2.0; max_open=5; quantile=0.9; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P2` : fee=0.0005; hold_days=3; k=2.0; max_open=5; quantile=0.9; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P3` : fee=0.0005; hold_days=1; k=2.0; max_open=5; quantile=0.95; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P4` : fee=0.0005; hold_days=3; k=2.0; max_open=5; quantile=0.95; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P5` : fee=0.0005; hold_days=1; k=3.0; max_open=5; quantile=0.9; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P6` : fee=0.0005; hold_days=3; k=3.0; max_open=5; quantile=0.9; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P7` : fee=0.0005; hold_days=1; k=3.0; max_open=5; quantile=0.95; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P8` : fee=0.0005; hold_days=3; k=3.0; max_open=5; quantile=0.95; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=true
- `P9` : fee=0.0005; hold_days=3; k=2.0; max_open=5; quantile=0.9; risk=0.01; slip=0.00025; stop_vol=2.0; use_funding=false

### monthly-budget-2026-11-17\results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 18.

Repères de période : start : 2019-11-16T00:00:00+00:00 ; endExclusive : 2026-11-16T00:00:00+00:00 ; Bornes enregistrées dans les résultats : 2019-11-16T00:00:00+00:00 à 2026-11-16T00:00:00+00:00 (endExclusive); 2024-01-01T00:00:00+00:00 à 2026-11-16T00:00:00+00:00 (endExclusive).

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / sevenYears_200_monthly_base` | 721 555.75 | 51.18 | 845 | — |
| `results / sevenYears_200_monthly_stress` | 484 991.53 | 49.56 | 845 | — |
| `results / sevenYears_200_annual_base` | 428 065.87 | 51.18 | 845 | — |
| `results / sevenYears_200_annual_stress` | 331 958.11 | 51.01 | 845 | — |
| `results / sevenYears_500_monthly_base` | 1 070 044.88 | 51.18 | 845 | — |
| `results / sevenYears_500_monthly_stress` | 605 600.49 | 48.36 | 845 | — |
| `results / sevenYears_500_annual_base` | 776 555.00 | 51.18 | 845 | — |
| `results / sevenYears_500_annual_stress` | 501 979.36 | 49.41 | 845 | — |
| `results / sevenYears_750_monthly_base` | 1 360 452.48 | 51.18 | 845 | — |
| `results / sevenYears_750_monthly_stress` | 714 180.11 | 47.52 | 845 | — |
| `results / sevenYears_750_annual_base` | 1 066 962.61 | 51.18 | 845 | — |
| `results / sevenYears_750_annual_stress` | 604 473.68 | 48.37 | 845 | — |
| `results / recent_200_monthly_base` | 4 255.00 | 50.31 | 406 | — |
| `results / recent_200_monthly_stress` | 3 296.88 | 54.27 | 406 | — |
| `results / recent_500_monthly_base` | 5 518.21 | 50.77 | 406 | — |
| `results / recent_500_monthly_stress` | 4 175.15 | 54.71 | 406 | — |
| `results / recent_750_monthly_base` | 6 570.88 | 50.90 | 406 | — |
| `results / recent_750_monthly_stress` | 4 907.05 | 54.83 | 406 | — |

Paramètres individuels : non retrouvés automatiquement.


### multiasset-2026-12-08\results.json

Source locale sous `research\results` ; unité des capitaux : EUR.
Résultats enregistrés dans cet index : 18.

Repères de période : selection : 2019-11-05 à 2024-11-01 ; verification : 2024-11-01 à 2026-11-04 ; full : 2019-11-05 à 2026-11-04.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / selection / opti` | 1 530 043.38 | 48.34 | — | P1 |
| `results / selection / opti_lower_risk` | 447 501.03 | 40.14 | — | P2 |
| `results / selection / opti_etf` | 1 073 556.47 | 48.27 | — | P3 |
| `results / selection_double_costs / opti` | 975 299.77 | 52.83 | — | P1 |
| `results / selection_double_costs / opti_lower_risk` | 325 038.79 | 41.24 | — | P2 |
| `results / selection_double_costs / opti_etf` | 685 227.20 | 52.73 | — | P3 |
| `results / verification / opti` | 23 561.62 | 47.61 | — | P1 |
| `results / verification / opti_lower_risk` | 17 719.18 | 36.65 | — | P2 |
| `results / verification / opti_etf` | 18 462.99 | 42.02 | — | P3 |
| `results / verification_double_costs / opti` | 17 814.48 | 49.80 | — | P1 |
| `results / verification_double_costs / opti_lower_risk` | 14 537.75 | 38.49 | — | P2 |
| `results / verification_double_costs / opti_etf` | 14 433.03 | 43.08 | — | P3 |
| `results / full / opti` | 7 230 492.44 | 48.34 | — | P1 |
| `results / full / opti_lower_risk` | 1 590 364.42 | 40.14 | — | P2 |
| `results / full / opti_etf` | 5 064 770.73 | 48.27 | — | P3 |
| `results / full_double_costs / opti` | 3 491 725.52 | 52.82 | — | P1 |
| `results / full_double_costs / opti_lower_risk` | 949 645.02 | 41.23 | — | P2 |
| `results / full_double_costs / opti_etf` | 2 447 621.93 | 52.72 | — | P3 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : 100% opti, risk 2%/1%
- `P2` : 100% opti, risk 1.4%/0.7%
- `P3` : 70% opti at 2%/1%, 30% equal-weight 8 ETFs, no rebalancing

### new-strategies-2026-12-07\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 76.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `reference / selection` | 147 088.64 | 48.43 | — | — |
| `reference / verification` | 2 374.00 | 48.17 | — | — |
| `reference / verification_double` | 1 796.72 | 50.33 | — | — |
| `reference / full` | 698 375.80 | 48.43 | — | — |
| `variants / T2_paper_long_only / selection` | 921.35 | 11.60 | — | P1 |
| `variants / T2_paper_long_only / verification` | 561.03 | 9.85 | — | P1 |
| `variants / T2_paper_long_only / verification_double` | 555.48 | 10.19 | — | P1 |
| `variants / T2_paper_long_only / full` | 1 032.18 | 11.60 | — | P1 |
| `variants / T2_paper_long_only / sleeve / selection` | 45 560.34 | 38.28 | — | P1 |
| `variants / T2_paper_long_only / sleeve / verification` | 1 794.16 | 37.30 | — | P1 |
| `variants / T2_paper_long_only / sleeve / verification_double` | 1 471.09 | 39.07 | — | P1 |
| `variants / T2_paper_long_only / sleeve / full` | 162 698.61 | 38.28 | — | P1 |
| `variants / T2_long_short / selection` | 739.15 | 19.59 | — | P2 |
| `variants / T2_long_short / verification` | 533.27 | 11.35 | — | P2 |
| `variants / T2_long_short / verification_double` | 524.14 | 11.96 | — | P2 |
| `variants / T2_long_short / full` | 787.11 | 19.59 | — | P2 |
| `variants / T2_long_short / sleeve / selection` | 42 600.38 | 38.47 | — | P2 |
| `variants / T2_long_short / sleeve / verification` | 1 762.09 | 38.55 | — | P2 |
| `variants / T2_long_short / sleeve / verification_double` | 1 441.11 | 40.31 | — | P2 |
| `variants / T2_long_short / sleeve / full` | 149 377.91 | 38.55 | — | P2 |
| `variants / T2_short_lookbacks / selection` | 1 081.58 | 13.68 | — | P3 |
| `variants / T2_short_lookbacks / verification` | 579.35 | 12.38 | — | P3 |
| `variants / T2_short_lookbacks / verification_double` | 567.81 | 13.12 | — | P3 |
| `variants / T2_short_lookbacks / full` | 1 251.15 | 13.68 | — | P3 |
| `variants / T2_short_lookbacks / sleeve / selection` | 47 214.43 | 38.32 | — | P3 |
| `variants / T2_short_lookbacks / sleeve / verification` | 1 792.79 | 37.68 | — | P3 |
| `variants / T2_short_lookbacks / sleeve / verification_double` | 1 465.63 | 39.47 | — | P3 |
| `variants / T2_short_lookbacks / sleeve / full` | 168 542.31 | 38.32 | — | P3 |
| `variants / T1_carry_5_0 / selection` | 904.18 | 7.44 | — | P4 |
| `variants / T1_carry_5_0 / verification` | 473.45 | 6.95 | — | P4 |
| `variants / T1_carry_5_0 / verification_double` | 425.82 | 16.15 | — | P4 |
| `variants / T1_carry_5_0 / full` | 857.87 | 7.44 | — | P4 |
| `variants / T1_carry_5_0 / sleeve / selection` | 46 508.39 | 35.53 | — | P4 |
| `variants / T1_carry_5_0 / sleeve / verification` | 1 742.19 | 37.08 | — | P4 |
| `variants / T1_carry_5_0 / sleeve / verification_double` | 1 387.60 | 39.08 | — | P4 |
| `variants / T1_carry_5_0 / sleeve / full` | 161 137.94 | 37.08 | — | P4 |
| `variants / T1_carry_5_2 / selection` | 850.27 | 11.13 | — | P5 |
| `variants / T1_carry_5_2 / verification` | 444.45 | 12.48 | — | P5 |
| `variants / T1_carry_5_2 / verification_double` | 376.85 | 25.60 | — | P5 |
| `variants / T1_carry_5_2 / full` | 756.63 | 16.23 | — | P5 |
| `variants / T1_carry_5_2 / sleeve / selection` | 45 660.27 | 35.86 | — | P5 |
| `variants / T1_carry_5_2 / sleeve / verification` | 1 710.11 | 37.17 | — | P5 |
| `variants / T1_carry_5_2 / sleeve / verification_double` | 1 338.40 | 39.25 | — | P5 |
| `variants / T1_carry_5_2 / sleeve / full` | 155 249.13 | 37.17 | — | P5 |
| `variants / T1_carry_10_0 / selection` | 965.09 | 2.53 | — | P6 |
| `variants / T1_carry_10_0 / verification` | 501.15 | 1.59 | — | P6 |
| `variants / T1_carry_10_0 / verification_double` | 482.14 | 5.05 | — | P6 |
| `variants / T1_carry_10_0 / full` | 968.30 | 2.53 | — | P6 |
| `variants / T1_carry_10_0 / sleeve / selection` | 47 393.15 | 35.45 | — | P6 |
| `variants / T1_carry_10_0 / sleeve / verification` | 1 772.76 | 36.86 | — | P6 |
| `variants / T1_carry_10_0 / sleeve / verification_double` | 1 441.48 | 38.64 | — | P6 |
| `variants / T1_carry_10_0 / sleeve / full` | 167 043.02 | 36.86 | — | P6 |
| `variants / T1_carry_10_5 / selection` | 887.69 | 5.56 | — | P7 |
| `variants / T1_carry_10_5 / verification` | 485.26 | 4.34 | — | P7 |
| `variants / T1_carry_10_5 / verification_double` | 456.47 | 9.80 | — | P7 |
| `variants / T1_carry_10_5 / full` | 862.44 | 5.56 | — | P7 |
| `variants / T1_carry_10_5 / sleeve / selection` | 46 282.67 | 35.73 | — | P7 |
| `variants / T1_carry_10_5 / sleeve / verification` | 1 756.34 | 36.86 | — | P7 |
| `variants / T1_carry_10_5 / sleeve / verification_double` | 1 418.74 | 38.64 | — | P7 |
| `variants / T1_carry_10_5 / sleeve / full` | 161 622.51 | 36.86 | — | P7 |
| `variants / T1_carry_20_0 / selection` | 955.48 | 0.79 | — | P8 |
| `variants / T1_carry_20_0 / verification` | 506.58 | 0.15 | — | P8 |
| `variants / T1_carry_20_0 / verification_double` | 504.09 | 0.40 | — | P8 |
| `variants / T1_carry_20_0 / full` | 968.06 | 0.79 | — | P8 |
| `variants / T1_carry_20_0 / sleeve / selection` | 47 292.07 | 35.53 | — | P8 |
| `variants / T1_carry_20_0 / sleeve / verification` | 1 779.05 | 36.84 | — | P8 |
| `variants / T1_carry_20_0 / sleeve / verification_double` | 1 460.97 | 38.58 | — | P8 |
| `variants / T1_carry_20_0 / sleeve / full` | 167 254.00 | 36.84 | — | P8 |
| `variants / T1_carry_20_10 / selection` | 879.07 | 0.71 | — | P9 |
| `variants / T1_carry_20_10 / verification` | 504.28 | 0.28 | — | P9 |
| `variants / T1_carry_20_10 / verification_double` | 501.44 | 0.63 | — | P9 |
| `variants / T1_carry_20_10 / full` | 886.60 | 0.71 | — | P9 |
| `variants / T1_carry_20_10 / sleeve / selection` | 46 204.69 | 35.90 | — | P9 |
| `variants / T1_carry_20_10 / sleeve / verification` | 1 776.72 | 36.84 | — | P9 |
| `variants / T1_carry_20_10 / sleeve / verification_double` | 1 458.82 | 38.58 | — | P9 |
| `variants / T1_carry_20_10 / sleeve / full` | 163 193.91 | 36.84 | — | P9 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : cap=2.0; fee=0.0005; long_short=false; lookbacks=[5,10,20,30,60,90,150,250,360]; slip=0.00025; threshold=0.2; vol_days=90; vol_target=0.25
- `P2` : cap=2.0; fee=0.0005; long_short=true; lookbacks=[5,10,20,30,60,90,150,250,360]; slip=0.00025; threshold=0.2; vol_days=90; vol_target=0.25
- `P3` : cap=2.0; fee=0.0005; long_short=false; lookbacks=[5,10,20,30]; slip=0.00025; threshold=0.2; vol_days=90; vol_target=0.25
- `P4` : entry_apr=0.05; exit_apr=0.0; hedge_ratio=0.6666666666666666; perp_fee=0.0005; slip=0.00025; spot_fee=0.001
- `P5` : entry_apr=0.05; exit_apr=0.025; hedge_ratio=0.6666666666666666; perp_fee=0.0005; slip=0.00025; spot_fee=0.001
- `P6` : entry_apr=0.1; exit_apr=0.0; hedge_ratio=0.6666666666666666; perp_fee=0.0005; slip=0.00025; spot_fee=0.001
- `P7` : entry_apr=0.1; exit_apr=0.05; hedge_ratio=0.6666666666666666; perp_fee=0.0005; slip=0.00025; spot_fee=0.001
- `P8` : entry_apr=0.2; exit_apr=0.0; hedge_ratio=0.6666666666666666; perp_fee=0.0005; slip=0.00025; spot_fee=0.001
- `P9` : entry_apr=0.2; exit_apr=0.1; hedge_ratio=0.6666666666666666; perp_fee=0.0005; slip=0.00025; spot_fee=0.001

### objectif-2m-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 130.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; recent : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00.

Règles complémentaires : dynamicRisk : Au moment de chaque entree, baisse du capital marque depuis le sommet horaire precedent; pertes par gap d ouverture traitees avant dimensionnement. Moderate: 75% du risque a -15%, 50% a -30%; forte: 50% puis 25%. Le risque initial revient quand la baisse diminue.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference_15 / full` | 1 134 814.10 | 54.13 | 1 003 | P1 |
| `runs / reference_15 / selection` | 209 606.32 | 53.75 | 674 | P1 |
| `runs / reference_15 / recent` | 2 707.01 | 54.13 | 329 | P1 |
| `runs / reference_15 / recent_double` | 1 612.68 | 59.57 | 335 | P1 |
| `runs / reference_15 / recent_delay` | 2 303.99 | 54.68 | 336 | P1 |
| `runs / risk_15_075 / full` | 386 116.79 | 44.87 | 1 010 | P2 |
| `runs / risk_15_075 / selection` | 90 165.89 | 44.87 | 678 | P2 |
| `runs / risk_15_075 / recent` | 2 141.15 | 44.82 | 332 | P2 |
| `runs / risk_15_075 / recent_double` | 1 472.80 | 49.62 | 336 | P2 |
| `runs / risk_15_075 / recent_delay` | 1 929.19 | 45.38 | 337 | P2 |
| `runs / risk_10_05 / full` | 76 925.85 | 37.07 | 1 010 | P3 |
| `runs / risk_10_05 / selection` | 24 572.60 | 37.07 | 678 | P3 |
| `runs / risk_10_05 / recent` | 1 565.28 | 33.31 | 332 | P3 |
| `runs / risk_10_05 / recent_double` | 1 217.86 | 36.56 | 336 | P3 |
| `runs / risk_10_05 / recent_delay` | 1 459.18 | 33.81 | 337 | P3 |
| `runs / drawdown_moderate / full` | 174 498.73 | 43.79 | 1 010 | P4 |
| `runs / drawdown_moderate / selection` | 58 474.57 | 43.79 | 678 | P4 |
| `runs / drawdown_moderate / recent` | 2 143.75 | 41.79 | 332 | P4 |
| `runs / drawdown_moderate / recent_double` | 1 411.02 | 46.54 | 336 | P4 |
| `runs / drawdown_moderate / recent_delay` | 1 508.70 | 41.64 | 337 | P4 |
| `runs / drawdown_strong / full` | 66 207.48 | 36.95 | 1 010 | P5 |
| `runs / drawdown_strong / selection` | 33 945.27 | 36.95 | 678 | P5 |
| `runs / drawdown_strong / recent` | 1 808.95 | 34.72 | 332 | P5 |
| `runs / drawdown_strong / recent_double` | 1 346.75 | 39.25 | 336 | P5 |
| `runs / drawdown_strong / recent_delay` | 1 393.73 | 35.84 | 337 | P5 |
| `runs / leverage_3 / full` | 338 749.36 | 58.77 | 906 | P6 |
| `runs / leverage_3 / selection` | 109 524.16 | 58.77 | 621 | P6 |
| `runs / leverage_3 / recent` | 1 546.46 | 50.41 | 285 | P6 |
| `runs / leverage_3 / recent_double` | 1 036.19 | 53.54 | 289 | P6 |
| `runs / leverage_3 / recent_delay` | 1 684.82 | 49.93 | 292 | P6 |
| `runs / volume_15 / full` | 3 233 112.47 | 66.34 | 1 233 | P7 |
| `runs / volume_15 / selection` | 875 595.27 | 49.55 | 850 | P7 |
| `runs / volume_15 / recent` | 1 846.24 | 66.34 | 383 | P7 |
| `runs / volume_15 / recent_double` | 1 043.73 | 72.60 | 390 | P7 |
| `runs / volume_15 / recent_delay` | 1 610.46 | 66.73 | 382 | P7 |
| `runs / volume_25 / full` | 1 134 089.82 | 49.82 | 768 | P8 |
| `runs / volume_25 / selection` | 284 065.22 | 47.62 | 509 | P8 |
| `runs / volume_25 / recent` | 1 996.18 | 49.82 | 259 | P8 |
| `runs / volume_25 / recent_double` | 1 314.90 | 54.06 | 262 | P8 |
| `runs / volume_25 / recent_delay` | 1 790.94 | 48.07 | 262 | P8 |
| `runs / entry4_10 / full` | 1 085 057.86 | 59.54 | 1 094 | P9 |
| `runs / entry4_10 / selection` | 264 258.55 | 55.73 | 731 | P9 |
| `runs / entry4_10 / recent` | 2 053.02 | 59.54 | 363 | P9 |
| `runs / entry4_10 / recent_double` | 1 186.98 | 63.64 | 370 | P9 |
| `runs / entry4_10 / recent_delay` | 1 375.08 | 59.62 | 377 | P9 |
| `runs / entry4_40 / full` | 787 272.37 | 62.88 | 902 | P10 |
| `runs / entry4_40 / selection` | 223 286.41 | 62.88 | 606 | P10 |
| `runs / entry4_40 / recent` | 1 762.92 | 57.71 | 296 | P10 |
| `runs / entry4_40 / recent_double` | 1 126.93 | 61.68 | 302 | P10 |
| `runs / entry4_40 / recent_delay` | 1 761.07 | 57.62 | 294 | P10 |
| `runs / entry1_80 / full` | 1 411 513.34 | 55.53 | 1 058 | P11 |
| `runs / entry1_80 / selection` | 282 139.50 | 55.53 | 710 | P11 |
| `runs / entry1_80 / recent` | 2 501.45 | 55.45 | 348 | P11 |
| `runs / entry1_80 / recent_double` | 1 455.87 | 61.19 | 354 | P11 |
| `runs / entry1_80 / recent_delay` | 2 271.06 | 54.32 | 351 | P11 |
| `runs / entry1_240 / full` | 1 167 335.17 | 54.13 | 970 | P12 |
| `runs / entry1_240 / selection` | 221 141.61 | 51.78 | 651 | P12 |
| `runs / entry1_240 / recent` | 2 639.34 | 54.13 | 319 | P12 |
| `runs / entry1_240 / recent_double` | 1 638.80 | 58.51 | 324 | P12 |
| `runs / entry1_240 / recent_delay` | 2 271.25 | 54.68 | 325 | P12 |
| `runs / btc_ema_200 / full` | 656 017.03 | 62.18 | 1 074 | P13 |
| `runs / btc_ema_200 / selection` | 190 386.18 | 62.18 | 715 | P13 |
| `runs / btc_ema_200 / recent` | 1 722.86 | 58.88 | 359 | P13 |
| `runs / btc_ema_200 / recent_double` | 1 033.92 | 62.81 | 361 | P13 |
| `runs / btc_ema_200 / recent_delay` | 1 250.76 | 58.57 | 368 | P13 |
| `runs / btc_ema_400 / full` | 855 294.59 | 53.60 | 968 | P14 |
| `runs / btc_ema_400 / selection` | 156 336.62 | 53.60 | 659 | P14 |
| `runs / btc_ema_400 / recent` | 2 735.43 | 50.14 | 309 | P14 |
| `runs / btc_ema_400 / recent_double` | 1 890.17 | 53.20 | 311 | P14 |
| `runs / btc_ema_400 / recent_delay` | 2 315.48 | 49.92 | 316 | P14 |
| `runs / trail4_15 / full` | 1 476 646.09 | 54.27 | 946 | P15 |
| `runs / trail4_15 / selection` | 281 153.48 | 51.50 | 627 | P15 |
| `runs / trail4_15 / recent` | 2 626.05 | 54.27 | 319 | P15 |
| `runs / trail4_15 / recent_double` | 1 624.83 | 59.54 | 324 | P15 |
| `runs / trail4_15 / recent_delay` | 2 447.33 | 55.03 | 326 | P15 |
| `runs / trail4_20 / full` | 1 397 241.83 | 59.56 | 923 | P16 |
| `runs / trail4_20 / selection` | 298 593.44 | 58.47 | 614 | P16 |
| `runs / trail4_20 / recent` | 2 420.95 | 55.83 | 308 | P16 |
| `runs / trail4_20 / recent_double` | 1 362.05 | 65.27 | 317 | P16 |
| `runs / trail4_20 / recent_delay` | 2 116.77 | 53.97 | 319 | P16 |
| `runs / trail1_60 / full` | 1 277 217.76 | 55.19 | 986 | P17 |
| `runs / trail1_60 / selection` | 246 192.39 | 51.38 | 662 | P17 |
| `runs / trail1_60 / recent` | 2 593.94 | 55.19 | 324 | P17 |
| `runs / trail1_60 / recent_double` | 1 567.92 | 60.71 | 331 | P17 |
| `runs / trail1_60 / recent_delay` | 2 378.74 | 55.34 | 330 | P17 |
| `runs / trail1_80 / full` | 1 132 362.93 | 55.36 | 978 | P18 |
| `runs / trail1_80 / selection` | 227 243.96 | 53.84 | 656 | P18 |
| `runs / trail1_80 / recent` | 2 547.55 | 55.36 | 321 | P18 |
| `runs / trail1_80 / recent_double` | 1 524.62 | 60.87 | 329 | P18 |
| `runs / trail1_80 / recent_delay` | 2 165.85 | 55.50 | 330 | P18 |
| `runs / rank_breakout / full` | 1 284 095.02 | 56.01 | 1 005 | P19 |
| `runs / rank_breakout / selection` | 284 239.80 | 49.08 | 671 | P19 |
| `runs / rank_breakout / recent` | 2 258.82 | 56.01 | 334 | P19 |
| `runs / rank_breakout / recent_double` | 1 349.66 | 63.04 | 339 | P19 |
| `runs / rank_breakout / recent_delay` | 1 713.94 | 57.81 | 342 | P19 |
| `runs / slots_4 / full` | 1 265 131.90 | 63.56 | 1 214 | P20 |
| `runs / slots_4 / selection` | 353 559.94 | 63.56 | 810 | P20 |
| `runs / slots_4 / recent` | 1 789.13 | 60.35 | 404 | P20 |
| `runs / slots_4 / recent_double` | 998.21 | 66.59 | 409 | P20 |
| `runs / slots_4 / recent_delay` | 1 481.39 | 62.82 | 410 | P20 |
| `runs / short_half / full` | 816 858.22 | 52.93 | 1 004 | P21 |
| `runs / short_half / selection` | 139 815.50 | 52.93 | 674 | P21 |
| `runs / short_half / recent` | 2 921.20 | 47.91 | 330 | P21 |
| `runs / short_half / recent_double` | 1 883.66 | 54.87 | 336 | P21 |
| `runs / short_half / recent_delay` | 2 555.80 | 47.74 | 337 | P21 |
| `runs / reinforcement_risk_half / full` | 589 064.27 | 53.39 | 1 010 | P22 |
| `runs / reinforcement_risk_half / selection` | 137 672.72 | 50.30 | 678 | P22 |
| `runs / reinforcement_risk_half / recent` | 2 139.36 | 53.39 | 332 | P22 |
| `runs / reinforcement_risk_half / recent_double` | 1 393.07 | 58.42 | 336 | P22 |
| `runs / reinforcement_risk_half / recent_delay` | 1 782.68 | 52.83 | 337 | P22 |
| `runs / reinforcement_slot_075 / full` | 1 058 272.98 | 56.72 | 910 | P23 |
| `runs / reinforcement_slot_075 / selection` | 245 742.67 | 56.72 | 611 | P23 |
| `runs / reinforcement_slot_075 / recent` | 2 153.21 | 55.02 | 299 | P23 |
| `runs / reinforcement_slot_075 / recent_double` | 1 360.73 | 60.48 | 303 | P23 |
| `runs / reinforcement_slot_075 / recent_delay` | 2 076.07 | 54.68 | 304 | P23 |
| `runs / partial_3r / full` | 153 527.22 | 50.43 | 1 011 | P24 |
| `runs / partial_3r / selection` | 47 155.26 | 44.68 | 682 | P24 |
| `runs / partial_3r / recent` | 1 627.89 | 50.43 | 329 | P24 |
| `runs / partial_3r / recent_double` | 1 010.06 | 56.51 | 335 | P24 |
| `runs / partial_3r / recent_delay` | 1 375.82 | 52.24 | 336 | P24 |
| `runs / take_profit_4r / full` | 52 971.95 | 51.63 | 1 309 | P25 |
| `runs / take_profit_4r / selection` | 18 186.10 | 43.71 | 880 | P25 |
| `runs / take_profit_4r / recent` | 1 456.39 | 51.63 | 429 | P25 |
| `runs / take_profit_4r / recent_double` | 824.35 | 57.50 | 435 | P25 |
| `runs / take_profit_4r / recent_delay` | 1 030.36 | 58.87 | 438 | P25 |
| `runs / breakeven_2r / full` | 346 947.83 | 60.23 | 1 027 | P26 |
| `runs / breakeven_2r / selection` | 76 584.39 | 60.23 | 691 | P26 |
| `runs / breakeven_2r / recent` | 2 265.13 | 53.07 | 336 | P26 |
| `runs / breakeven_2r / recent_double` | 1 352.57 | 58.59 | 342 | P26 |
| `runs / breakeven_2r / recent_delay` | 2 312.01 | 53.89 | 341 | P26 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.0075; risk4=0.015; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.005; risk4=0.01; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="moderate"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="strong"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=3; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=1.5
- `P8` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.5
- `P9` : btc_ema=300; btc_exempt=false; channel1=160; channel4=10; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P10` : btc_ema=300; btc_exempt=false; channel1=160; channel4=40; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P11` : btc_ema=300; btc_exempt=false; channel1=80; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P12` : btc_ema=300; btc_exempt=false; channel1=240; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P13` : btc_ema=200; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P14` : btc_ema=400; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P15` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P16` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=20; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P17` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=60; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P18` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=80; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P19` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="breakout"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P20` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=4; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P21` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=0.5; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P22` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.005; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P23` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.75; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P24` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=3; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P25` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=4; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P26` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=2; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### objectif-2m-stress-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 24.

Périodes exactes : non extraites automatiquement.

Règles complémentaires : impactModel : Hypothese non calibree: +5 points de base a 0,1% du volume horaire precedent, racine carree, plafond +2%; si volume indisponible +2%. Applique a l entree et a la sortie; ne represente pas un carnet reel.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference_15 / envelope` | 1 134 814.10 | 54.13 | 1 003 | P1 |
| `runs / reference_15 / double` | 311 224.13 | 61.90 | 1 017 | P1 |
| `runs / reference_15 / impact` | 378 280.58 | 66.34 | 1 021 | P1 |
| `runs / reference_15 / combined` | 55 529.71 | 70.05 | 1 018 | P1 |
| `runs / volume_15 / envelope` | 3 233 112.47 | 66.34 | 1 233 | P2 |
| `runs / volume_15 / double` | 756 536.32 | 72.60 | 1 245 | P2 |
| `runs / volume_15 / impact` | 595 922.62 | 79.89 | 1 261 | P2 |
| `runs / volume_15 / combined` | 100 603.42 | 75.05 | 1 224 | P2 |
| `runs / entry1_240 / envelope` | 1 167 335.17 | 54.13 | 970 | P3 |
| `runs / entry1_240 / double` | 329 878.63 | 60.01 | 982 | P3 |
| `runs / entry1_240 / impact` | 381 174.89 | 65.00 | 987 | P3 |
| `runs / entry1_240 / combined` | 57 577.07 | 67.30 | 982 | P3 |
| `runs / btc_ema_400 / envelope` | 855 294.59 | 53.60 | 968 | P4 |
| `runs / btc_ema_400 / double` | 301 512.21 | 60.89 | 973 | P4 |
| `runs / btc_ema_400 / impact` | 378 593.75 | 59.69 | 976 | P4 |
| `runs / btc_ema_400 / combined` | 34 751.26 | 69.68 | 968 | P4 |
| `runs / trail4_15 / envelope` | 1 476 646.09 | 54.27 | 946 | P5 |
| `runs / trail4_15 / double` | 446 282.45 | 59.89 | 961 | P5 |
| `runs / trail4_15 / impact` | 516 031.89 | 67.46 | 965 | P5 |
| `runs / trail4_15 / combined` | 68 522.36 | 70.24 | 968 | P5 |
| `runs / short_half / envelope` | 816 858.22 | 52.93 | 1 004 | P6 |
| `runs / short_half / double` | 288 071.64 | 58.93 | 1 018 | P6 |
| `runs / short_half / impact` | 367 734.06 | 58.74 | 1 019 | P6 |
| `runs / short_half / combined` | 66 091.86 | 67.08 | 1 018 | P6 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=1.5
- `P3` : btc_ema=300; btc_exempt=false; channel1=240; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=400; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; riskMode="fixed"; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=0.5; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v2-2026-12-02\04-validation.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 41.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; unseen_month : 2026-11-04T12:00:00+00:00 à data end.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / opti_reference / selection` | 139 579.87 | 51.18 | 566 | P1 |
| `runs / opti_reference / verification` | 1 866.59 | 49.01 | 277 | P1 |
| `runs / opti_reference / verification_double` | 1 442.87 | 53.16 | 277 | P1 |
| `runs / opti_reference / verification_delay` | 1 620.24 | 46.63 | 280 | P1 |
| `runs / opti_reference / full` | 521 076.05 | 51.18 | 843 | P1 |
| `runs / opti_reference / month` | 537.64 | 14.77 | 10 | P1 |
| `runs / H1_cap2_both / selection` | 80 467.44 | 46.17 | 414 | P2 |
| `runs / H1_cap4_both / selection` | 198 769.74 | 58.47 | 702 | P3 |
| `runs / H1_cap5_both / selection` | 235 613.07 | 61.20 | 811 | P4 |
| `runs / H1_cap99_both / selection` | 227 839.35 | 70.08 | 975 | P5 |
| `runs / H1_cap3_4h / selection` | 244 787.83 | 63.39 | 838 | P6 |
| `runs / H1_cap4_4h / selection` | 259 552.45 | 69.95 | 940 | P7 |
| `runs / H1_cap5_4h / selection` | 227 839.35 | 70.08 | 975 | P8 |
| `runs / H2_budget6_r1.2 / selection` | 69 801.99 | 49.55 | 888 | P9 |
| `runs / H2_budget6_r1.6 / selection` | 82 522.24 | 50.12 | 697 | P10 |
| `runs / H2_budget6_r2.0 / selection` | 147 088.64 | 51.04 | 630 | P11 |
| `runs / H2_budget6_r2.0 / verification` | 2 374.00 | 48.79 | 305 | P11 |
| `runs / H2_budget6_r2.0 / verification_double` | 1 796.72 | 51.29 | 305 | P11 |
| `runs / H2_budget6_r2.0 / verification_delay` | 1 940.94 | 46.43 | 308 | P11 |
| `runs / H2_budget6_r2.0 / full` | 698 375.80 | 51.04 | 935 | P11 |
| `runs / H2_budget6_r2.0 / month` | 537.64 | 14.77 | 10 | P11 |
| `runs / H2_budget8_r1.2 / selection` | 70 938.09 | 52.08 | 1 004 | P12 |
| `runs / H2_budget8_r1.6 / selection` | 170 592.63 | 58.76 | 886 | P13 |
| `runs / H2_budget8_r2.0 / selection` | 254 146.82 | 62.75 | 775 | P14 |
| `runs / H2_budget10_r1.2 / selection` | 67 275.13 | 53.89 | 1 033 | P15 |
| `runs / H2_budget10_r1.6 / selection` | 175 570.81 | 61.74 | 968 | P16 |
| `runs / H2_budget10_r2.0 / selection` | 244 391.77 | 66.30 | 876 | P17 |
| `runs / H3_h1free_r0.5 / selection` | 123 991.63 | 40.42 | 715 | P18 |
| `runs / H3_h1free_r0.5 / verification` | 1 525.45 | 45.41 | 346 | P18 |
| `runs / H3_h1free_r0.5 / verification_double` | 1 160.32 | 49.75 | 349 | P18 |
| `runs / H3_h1free_r0.5 / verification_delay` | 1 145.84 | 43.45 | 361 | P18 |
| `runs / H3_h1free_r0.5 / full` | 378 287.06 | 45.41 | 1 061 | P18 |
| `runs / H3_h1free_r0.5 / month` | 512.58 | 14.89 | 12 | P18 |
| `runs / H3_h1free_r1.0 / selection` | 291 574.19 | 40.77 | 715 | P19 |
| `runs / H3_h1free_r1.0 / verification` | 1 841.73 | 56.07 | 346 | P19 |
| `runs / H3_h1free_r1.0 / verification_double` | 1 287.83 | 60.73 | 349 | P19 |
| `runs / H3_h1free_r1.0 / verification_delay` | 1 168.05 | 52.76 | 361 | P19 |
| `runs / H3_h1free_r1.0 / full` | 1 074 001.33 | 56.07 | 1 061 | P19 |
| `runs / H3_h1free_r1.0 / month` | 522.87 | 14.79 | 12 | P19 |
| `runs / H4_btc_exempt / selection` | 222 431.76 | 55.32 | 582 | P20 |
| `runs / H1H4_cap4_4h_btc / selection` | 259 552.45 | 69.95 | 940 | P21 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=2; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=4; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=5; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="4h"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=4; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="4h"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P8` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=5; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="4h"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P9` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.006; risk4=0.012; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P10` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.008; risk4=0.016; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P11` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P12` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.006; risk4=0.012; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.08; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P13` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.008; risk4=0.016; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.08; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P14` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.08; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P15` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.006; risk4=0.012; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.1; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P16` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.008; risk4=0.016; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.1; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P17` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.1; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P18` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="none"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.005; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P19` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="none"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P20` : btc_ema=300; btc_exempt=true; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P21` : btc_ema=300; btc_exempt=true; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=4; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="4h"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v2-2026-12-02\02-oos-frozen-candidates.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 8.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; unseen_month : 2026-11-04T12:00:00+00:00 à data end.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `results / opti_reference` | 537.64 | 14.77 | 10 | P1 |
| `results / rank_breakout` | 544.56 | 15.05 | 10 | — |
| `results / candidate_stop1.5_cap` | 567.62 | 17.20 | 10 | — |
| `results / vol2.5_stop1.5` | 592.16 | 14.52 | 8 | — |
| `results / short_half_size` | 504.62 | 8.08 | 10 | — |
| `results / risk_split_1_2` | 521.52 | 8.08 | 10 | — |
| `results / trail4_15` | 534.21 | 15.31 | 10 | — |
| `results / combo_like` | 658.84 | 15.06 | 20 | — |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v2-2026-12-02\05-robustness-posthoc.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 66.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; unseen_month : 2026-11-04T12:00:00+00:00 à data end.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `neighbours / reference / full` | 521 076.05 | 51.18 | 843 | P1 |
| `neighbours / reference / verification` | 1 866.59 | 49.01 | 277 | P1 |
| `neighbours / winner / full` | 698 375.80 | 51.04 | 935 | — |
| `neighbours / winner / verification` | 2 374.00 | 48.79 | 305 | — |
| `neighbours / budget5_r1.8 / full` | 215 566.55 | 47.91 | 832 | — |
| `neighbours / budget5_r1.8 / verification` | 1 126.46 | 44.69 | 275 | — |
| `neighbours / budget5_r2.0 / full` | 330 219.70 | 51.36 | 832 | — |
| `neighbours / budget5_r2.0 / verification` | 1 171.22 | 48.08 | 275 | — |
| `neighbours / budget5_r2.2 / full` | 160 036.84 | 49.24 | 622 | — |
| `neighbours / budget5_r2.2 / verification` | 702.69 | 45.31 | 208 | — |
| `neighbours / budget6_r1.8 / full` | 441 979.67 | 47.61 | 935 | — |
| `neighbours / budget6_r1.8 / verification` | 2 193.32 | 45.41 | 305 | — |
| `neighbours / budget6_r2.2 / full` | 495 822.90 | 54.58 | 831 | — |
| `neighbours / budget6_r2.2 / verification` | 1 223.58 | 51.24 | 274 | — |
| `neighbours / budget7_r1.8 / full` | 410 156.22 | 54.06 | 1 047 | — |
| `neighbours / budget7_r1.8 / verification` | 1 635.71 | 52.17 | 350 | — |
| `neighbours / budget7_r2.0 / full` | 579 160.31 | 57.69 | 1 048 | — |
| `neighbours / budget7_r2.0 / verification` | 1 705.31 | 55.73 | 350 | — |
| `neighbours / budget7_r2.2 / full` | 922 869.56 | 54.24 | 933 | — |
| `neighbours / budget7_r2.2 / verification` | 2 409.48 | 51.95 | 304 | — |
| `years / 2020 / reference` | 2 883.85 | 35.48 | 94 | P1 |
| `years / 2020 / winner` | 3 034.32 | 35.48 | 101 | — |
| `years / 2021 / reference` | 3 699.29 | 45.55 | 90 | P1 |
| `years / 2021 / winner` | 3 621.66 | 45.55 | 101 | — |
| `years / 2022 / reference` | 981.63 | 26.99 | 109 | P1 |
| `years / 2022 / winner` | 1 075.03 | 27.99 | 125 | — |
| `years / 2023 / reference` | 1 656.24 | 35.04 | 137 | P1 |
| `years / 2023 / winner` | 1 516.35 | 36.89 | 150 | — |
| `years / 2024 / reference` | 1 077.15 | 51.18 | 140 | P1 |
| `years / 2024 / winner` | 1 128.73 | 51.04 | 159 | — |
| `years / 2025 / reference` | 739.18 | 42.38 | 143 | P1 |
| `years / 2025 / winner` | 817.34 | 43.32 | 162 | — |
| `years / 2026 / reference` | 587.60 | 49.01 | 118 | P1 |
| `years / 2026 / winner` | 666.23 | 48.79 | 124 | — |
| `stresses / fee_only_double / full / reference` | 321 067.89 | 54.07 | 843 | P1 |
| `stresses / fee_only_double / full / winner` | 411 511.46 | 54.21 | 935 | — |
| `stresses / fee_only_double / verification / reference` | 1 551.19 | 52.11 | 277 | P1 |
| `stresses / fee_only_double / verification / winner` | 1 941.96 | 50.40 | 305 | — |
| `stresses / slippage_10bp / full / reference` | 276 631.60 | 54.39 | 848 | P1 |
| `stresses / slippage_10bp / full / winner` | 354 846.74 | 54.55 | 940 | — |
| `stresses / slippage_10bp / verification / reference` | 1 448.59 | 53.96 | 279 | P1 |
| `stresses / slippage_10bp / verification / winner` | 1 810.55 | 52.45 | 307 | — |
| `stresses / double_costs / full / reference` | 266 895.01 | 55.10 | 843 | P1 |
| `stresses / double_costs / full / winner` | 337 234.82 | 55.34 | 935 | — |
| `stresses / double_costs / verification / reference` | 1 442.87 | 53.16 | 277 | P1 |
| `stresses / double_costs / verification / winner` | 1 796.72 | 51.29 | 305 | — |
| `stresses / entry_delay1h / full / reference` | 485 575.39 | 46.63 | 845 | P1 |
| `stresses / entry_delay1h / full / winner` | 527 249.40 | 46.43 | 944 | — |
| `stresses / entry_delay1h / verification / reference` | 1 620.24 | 46.63 | 280 | P1 |
| `stresses / entry_delay1h / verification / winner` | 1 940.94 | 46.43 | 308 | — |
| `stresses / adverse_funding / full / reference` | 250 374.83 | 53.28 | 843 | P1 |
| `stresses / adverse_funding / full / winner` | 325 705.67 | 53.25 | 935 | — |
| `stresses / adverse_funding / verification / reference` | 1 679.46 | 50.00 | 277 | P1 |
| `stresses / adverse_funding / verification / winner` | 2 120.19 | 49.27 | 305 | — |
| `stresses / current_exchange_filters / full / reference` | 499 969.64 | 51.25 | 844 | P1 |
| `stresses / current_exchange_filters / full / winner` | 668 897.11 | 51.11 | 936 | — |
| `stresses / current_exchange_filters / verification / reference` | 1 835.34 | 49.10 | 277 | P1 |
| `stresses / current_exchange_filters / verification / winner` | 2 354.95 | 48.73 | 305 | — |
| `stresses / impact_stress / full / reference` | 363 865.41 | 54.68 | 844 | P1 |
| `stresses / impact_stress / full / winner` | 469 890.11 | 53.24 | 936 | — |
| `stresses / impact_stress / verification / reference` | 1 842.57 | 49.32 | 277 | P1 |
| `stresses / impact_stress / verification / winner` | 2 340.15 | 48.93 | 305 | — |
| `stresses / combined_stress / full / reference` | 71 228.83 | 62.90 | 854 | P1 |
| `stresses / combined_stress / full / winner` | 75 922.75 | 62.84 | 952 | — |
| `stresses / combined_stress / verification / reference` | 1 115.85 | 52.53 | 280 | P1 |
| `stresses / combined_stress / verification / winner` | 1 292.60 | 50.75 | 308 | — |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=3; momentum_bars=168; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v2-2026-12-02\06-structural-neighbours-posthoc.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 30.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; unseen_month : 2026-11-04T12:00:00+00:00 à data end.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `ref_r1.6 / full` | 202 508.87 | — | — | — |
| `ref_r1.6 / verif` | 1 622.61 | — | — | — |
| `ref_r1.6 / verif_double` | 1 319.76 | — | — | — |
| `slots3_h1half_r1.6 / full` | 268 295.31 | — | — | — |
| `slots3_h1half_r1.6 / verif` | 2 000.57 | — | — | — |
| `slots3_h1half_r1.6 / verif_double` | 1 599.02 | — | — | — |
| `ref_r1.8 / full` | 331 081.80 | — | — | — |
| `ref_r1.8 / verif` | 1 750.30 | — | — | — |
| `ref_r1.8 / verif_double` | 1 387.75 | — | — | — |
| `slots3_h1half_r1.8 / full` | 441 979.67 | — | — | — |
| `slots3_h1half_r1.8 / verif` | 2 193.32 | — | — | — |
| `slots3_h1half_r1.8 / verif_double` | 1 705.74 | — | — | — |
| `ref_r2.0 / full` | 521 076.05 | — | — | — |
| `ref_r2.0 / verif` | 1 866.59 | — | — | — |
| `ref_r2.0 / verif_double` | 1 442.87 | — | — | — |
| `slots3_h1half_r2.0 / full` | 698 375.80 | — | — | — |
| `slots3_h1half_r2.0 / verif` | 2 374.00 | — | — | — |
| `slots3_h1half_r2.0 / verif_double` | 1 796.72 | — | — | — |
| `ref_r2.2 / full` | 802 045.05 | — | — | — |
| `ref_r2.2 / verif` | 1 994.89 | — | — | — |
| `ref_r2.2 / verif_double` | 1 506.20 | — | — | — |
| `slots3_h1half_r2.2 / full` | 922 869.56 | — | — | — |
| `slots3_h1half_r2.2 / verif` | 2 409.48 | — | — | — |
| `slots3_h1half_r2.2 / verif_double` | 1 778.75 | — | — | — |
| `ref_r2.4 / full` | 1 181 379.61 | — | — | — |
| `ref_r2.4 / verif` | 2 086.73 | — | — | — |
| `ref_r2.4 / verif_double` | 1 536.19 | — | — | — |
| `slots3_h1half_r2.4 / full` | 1 309 140.90 | — | — | — |
| `slots3_h1half_r2.4 / verif` | 2 452.43 | — | — | — |
| `slots3_h1half_r2.4 / verif_double` | 1 763.03 | — | — | — |

Paramètres individuels : non retrouvés automatiquement.


### opti-v3-2026-12-03\02-validation.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 31.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; unseen_month : 2026-11-04T12:00:00+00:00 à data end.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / opti_v2 / selection` | 147 088.64 | 51.04 | 630 | P1 |
| `runs / opti_v2 / verification` | 2 374.00 | 48.79 | 305 | P1 |
| `runs / opti_v2 / verification_double` | 1 796.72 | 51.29 | 305 | P1 |
| `runs / opti_v2 / verification_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `runs / opti_v2 / full` | 698 375.80 | 51.04 | 935 | P1 |
| `runs / opti_v2 / month` | 537.64 | 14.77 | 10 | P1 |
| `runs / H5_overflow_r0.5_b8 / selection` | 202 145.01 | 57.86 | 1 017 | P2 |
| `runs / H5_overflow_r0.5_b10 / selection` | 202 100.54 | 58.02 | 1 027 | P3 |
| `runs / H5_overflow_r1.0_b8 / selection` | 239 277.89 | 60.97 | 893 | P4 |
| `runs / H5_overflow_r1.0_b10 / selection` | 233 637.52 | 62.51 | 1 000 | P5 |
| `runs / H6_sleeves_70_norebal / selection` | 114 196.98 | 51.04 | 1 729 | P6 |
| `runs / H6_sleeves_70_norebal / verification` | 2 048.96 | 47.75 | 961 | P6 |
| `runs / H6_sleeves_70_norebal / verification_double` | 1 551.40 | 49.93 | 961 | P6 |
| `runs / H6_sleeves_70_norebal / verification_delay` | 1 736.67 | 45.86 | 957 | P6 |
| `runs / H6_sleeves_70_norebal / full` | 517 861.02 | 51.04 | 2 690 | P6 |
| `runs / H6_sleeves_70_norebal / month` | 574.00 | 14.87 | 30 | P6 |
| `runs / H6_sleeves_70_monthly / selection` | 103 543.55 | 50.91 | 1 729 | P7 |
| `runs / H6_sleeves_70_monthly / verification` | 2 013.34 | 47.00 | 961 | P7 |
| `runs / H6_sleeves_70_monthly / verification_double` | 1 526.16 | 49.20 | 961 | P7 |
| `runs / H6_sleeves_70_monthly / verification_delay` | 1 730.78 | 45.48 | 957 | P7 |
| `runs / H6_sleeves_70_monthly / full` | 416 937.69 | 50.91 | 2 690 | P7 |
| `runs / H6_sleeves_70_monthly / month` | 574.00 | 14.87 | 30 | P7 |
| `runs / H6_sleeves_50_norebal / selection` | 92 269.21 | 51.03 | 1 729 | P8 |
| `runs / H6_sleeves_50_norebal / verification` | 1 832.26 | 46.86 | 961 | P8 |
| `runs / H6_sleeves_50_norebal / verification_double` | 1 387.86 | 49.08 | 961 | P8 |
| `runs / H6_sleeves_50_norebal / verification_delay` | 1 600.48 | 45.38 | 957 | P8 |
| `runs / H6_sleeves_50_norebal / full` | 397 517.83 | 51.03 | 2 690 | P8 |
| `runs / H6_sleeves_50_norebal / month` | 598.24 | 14.93 | 30 | P8 |
| `runs / H6_sleeves_50_monthly / selection` | 79 809.65 | 50.88 | 1 729 | P9 |
| `runs / H7a_daily_added_r1 / selection` | 166 602.22 | 55.57 | 704 | P10 |
| `runs / H7b_daily_replaces_4h / selection` | 2 343.34 | 32.66 | 199 | P11 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.08; overflow_risk4=0.005; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.1; overflow_risk4=0.005; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.08; overflow_risk4=0.01; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.1; overflow_risk4=0.01; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : rebalance=false; weight=0.7
- `P7` : rebalance=true; weight=0.7
- `P8` : rebalance=false; weight=0.5
- `P9` : rebalance=true; weight=0.5
- `P10` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.01; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.07; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P11` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=24; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.0; risk_d=0.02; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v3-2026-12-03\03-equal-drawdown-posthoc.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 18.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; unseen_month : 2026-11-04T12:00:00+00:00 à data end.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `opti_v2_r2.0 / full` | 698 375.80 | — | — | — |
| `opti_v2_r2.0 / verif` | 2 374.00 | — | — | — |
| `opti_v2_r2.0 / verif_double` | 1 796.72 | — | — | — |
| `opti_v2_r2.2 / full` | 922 869.56 | — | — | — |
| `opti_v2_r2.2 / verif` | 2 409.48 | — | — | — |
| `opti_v2_r2.2 / verif_double` | 1 778.75 | — | — | — |
| `opti_v2_r2.4 / full` | 1 309 140.90 | — | — | — |
| `opti_v2_r2.4 / verif` | 2 452.43 | — | — | — |
| `opti_v2_r2.4 / verif_double` | 1 763.03 | — | — | — |
| `H5_overflow_r0.5_b8 / full` | 861 979.03 | — | — | P1 |
| `H5_overflow_r0.5_b8 / verif` | 2 132.08 | — | — | P1 |
| `H5_overflow_r0.5_b8 / verif_double` | 1 534.38 | — | — | P1 |
| `H5_overflow_r1.0_b8 / full` | 854 880.35 | — | — | P2 |
| `H5_overflow_r1.0_b8 / verif` | 1 786.38 | — | — | P2 |
| `H5_overflow_r1.0_b8 / verif_double` | 1 245.03 | — | — | P2 |
| `H7a_daily_added_r1 / full` | 661 894.56 | — | — | P3 |
| `H7a_daily_added_r1 / verif` | 1 986.45 | — | — | P3 |
| `H7a_daily_added_r1 / verif_double` | 1 456.31 | — | — | P3 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.08; overflow_risk4=0.005; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.08; overflow_risk4=0.01; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.06; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.01; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.07; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v3-2026-12-03\04-benchmark-all-strategies.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 20.

Repères de période : selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_before_month : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; unseen_month : 2026-11-04T12:00:00+00:00 à data end.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `Tendance 4H / full` | 22 380.64 | 38.51 | 965 | — |
| `Tendance 4H / verif` | 1 115.22 | 33.02 | 355 | — |
| `Tendance 4H / verif_double` | 941.89 | 36.30 | 355 | — |
| `Tendance 4H / since2025` | 742.34 | 31.59 | 334 | — |
| `Tendance 4H / month` | 596.35 | 10.88 | 9 | — |
| `4H + renfort 1H (combo) / full` | 96 659.86 | 51.24 | 1 755 | — |
| `4H + renfort 1H (combo) / verif` | 1 290.53 | 45.42 | 656 | — |
| `4H + renfort 1H (combo) / verif_double` | 979.00 | 49.42 | 656 | — |
| `4H + renfort 1H (combo) / since2025` | 683.47 | 43.47 | 616 | — |
| `4H + renfort 1H (combo) / month` | 658.84 | 15.06 | 20 | — |
| `Optimise actuel / full` | 521 076.05 | 51.18 | 843 | — |
| `Optimise actuel / verif` | 1 866.59 | 49.01 | 277 | — |
| `Optimise actuel / verif_double` | 1 442.87 | 53.16 | 277 | — |
| `Optimise actuel / since2025` | 856.87 | 49.01 | 262 | — |
| `Optimise actuel / month` | 537.64 | 14.77 | 10 | — |
| `Opti v2 (demi-place, 2 %) / full` | 698 375.80 | 51.04 | 935 | — |
| `Opti v2 (demi-place, 2 %) / verif` | 2 374.00 | 48.79 | 305 | — |
| `Opti v2 (demi-place, 2 %) / verif_double` | 1 796.72 | 51.29 | 305 | — |
| `Opti v2 (demi-place, 2 %) / since2025` | 1 074.24 | 48.79 | 287 | — |
| `Opti v2 (demi-place, 2 %) / month` | 537.64 | 14.77 | 10 | — |

Paramètres individuels : non retrouvés automatiquement.


### opti-v4-2026-12-03\02-runs-base.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 112.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `opti_v2 / selection` | 147 088.64 | 51.04 | 630 | P1 |
| `opti_v2 / verification` | 2 374.00 | 48.79 | 305 | P1 |
| `opti_v2 / verification_double` | 1 796.72 | 51.29 | 305 | P1 |
| `opti_v2 / verification_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `opti_v2 / full` | 698 375.80 | 51.04 | 935 | P1 |
| `opti_v2 / month` | 537.64 | 14.77 | 10 | P1 |
| `opti_v2 / train_2022` | 23 952.33 | 45.55 | 210 | P1 |
| `opti_v2 / test_2022` | 1 075.03 | 27.99 | 125 | P1 |
| `opti_v2 / train_2023` | 51 066.39 | 45.55 | 337 | P1 |
| `opti_v2 / test_2023` | 1 516.35 | 36.89 | 150 | P1 |
| `opti_v2 / train_2024` | 143 992.36 | 45.55 | 489 | P1 |
| `opti_v2 / test_2024` | 1 128.73 | 51.04 | 159 | P1 |
| `opti_v2 / train_2025` | 325 056.06 | 51.04 | 648 | P1 |
| `opti_v2 / test_2025` | 817.34 | 43.32 | 162 | P1 |
| `opti_v2 / train_2026` | 531 360.09 | 51.04 | 810 | P1 |
| `opti_v2 / test_2026` | 666.23 | 48.79 | 124 | P1 |
| `R1_stop1.5 / selection` | 209 606.32 | 53.75 | 674 | P2 |
| `R1_stop1.5 / verification` | 2 707.01 | 54.13 | 329 | P2 |
| `R1_stop1.5 / verification_double` | 1 612.68 | 59.57 | 335 | P2 |
| `R1_stop1.5 / verification_delay` | 2 303.99 | 54.68 | 336 | P2 |
| `R1_stop1.5 / full` | 1 134 814.10 | 54.13 | 1 003 | P2 |
| `R1_stop1.5 / month` | 567.62 | 17.20 | 10 | P2 |
| `R1_stop1.5 / train_2022` | 36 940.44 | 47.25 | 233 | P2 |
| `R1_stop1.5 / test_2022` | 1 324.08 | 33.14 | 133 | P2 |
| `R1_stop1.5 / train_2023` | 97 225.78 | 47.25 | 367 | P2 |
| `R1_stop1.5 / test_2023` | 1 234.20 | 48.06 | 157 | P2 |
| `R1_stop1.5 / train_2024` | 219 944.05 | 48.06 | 526 | P2 |
| `R1_stop1.5 / test_2024` | 1 283.90 | 53.75 | 167 | P2 |
| `R1_stop1.5 / train_2025` | 564 771.57 | 53.75 | 693 | P2 |
| `R1_stop1.5 / test_2025` | 868.61 | 49.60 | 176 | P2 |
| `R1_stop1.5 / train_2026` | 981 134.13 | 53.75 | 869 | P2 |
| `R1_stop1.5 / test_2026` | 584.98 | 54.13 | 133 | P2 |
| `R1_rank_breakout / selection` | 180 087.57 | 47.22 | 627 | P3 |
| `R1_rank_breakout / verification` | 2 082.63 | 48.49 | 309 | P3 |
| `R1_rank_breakout / verification_double` | 1 573.57 | 51.57 | 309 | P3 |
| `R1_rank_breakout / verification_delay` | 1 687.75 | 45.32 | 312 | P3 |
| `R1_rank_breakout / full` | 750 111.52 | 48.49 | 936 | P3 |
| `R1_rank_breakout / month` | 544.56 | 15.05 | 10 | P3 |
| `R1_rank_breakout / train_2022` | 22 780.63 | 47.22 | 211 | P3 |
| `R1_rank_breakout / test_2022` | 1 010.44 | 27.99 | 124 | P3 |
| `R1_rank_breakout / train_2023` | 44 280.46 | 47.22 | 338 | P3 |
| `R1_rank_breakout / test_2023` | 1 878.42 | 36.87 | 150 | P3 |
| `R1_rank_breakout / train_2024` | 154 674.82 | 47.22 | 490 | P3 |
| `R1_rank_breakout / test_2024` | 1 246.30 | 44.29 | 156 | P3 |
| `R1_rank_breakout / train_2025` | 385 543.40 | 47.22 | 646 | P3 |
| `R1_rank_breakout / test_2025` | 731.27 | 43.34 | 164 | P3 |
| `R1_rank_breakout / train_2026` | 563 875.23 | 47.22 | 810 | P3 |
| `R1_rank_breakout / test_2026` | 674.32 | 48.49 | 125 | P3 |
| `R1_trail4_15 / selection` | 175 050.29 | 46.42 | 586 | P4 |
| `R1_trail4_15 / verification` | 2 133.40 | 49.67 | 292 | P4 |
| `R1_trail4_15 / verification_double` | 1 568.82 | 53.11 | 293 | P4 |
| `R1_trail4_15 / verification_delay` | 2 151.75 | 47.46 | 290 | P4 |
| `R1_trail4_15 / full` | 746 905.17 | 49.67 | 878 | P4 |
| `R1_trail4_15 / month` | 534.21 | 15.31 | 10 | P4 |
| `R1_trail4_15 / train_2022` | 27 812.77 | 46.42 | 195 | P4 |
| `R1_trail4_15 / test_2022` | 992.66 | 26.87 | 118 | P4 |
| `R1_trail4_15 / train_2023` | 56 492.16 | 46.42 | 314 | P4 |
| `R1_trail4_15 / test_2023` | 1 615.82 | 37.41 | 139 | P4 |
| `R1_trail4_15 / train_2024` | 169 741.47 | 46.42 | 455 | P4 |
| `R1_trail4_15 / test_2024` | 1 529.16 | 45.51 | 147 | P4 |
| `R1_trail4_15 / train_2025` | 506 606.34 | 46.42 | 603 | P4 |
| `R1_trail4_15 / test_2025` | 774.72 | 42.34 | 156 | P4 |
| `R1_trail4_15 / train_2026` | 784 951.30 | 46.42 | 759 | P4 |
| `R1_trail4_15 / test_2026` | 482.33 | 49.67 | 118 | P4 |
| `R1_short_half / selection` | 109 054.85 | 49.33 | 630 | P5 |
| `R1_short_half / verification` | 2 524.42 | 41.44 | 305 | P5 |
| `R1_short_half / verification_double` | 2 024.09 | 45.36 | 305 | P5 |
| `R1_short_half / verification_delay` | 2 123.75 | 43.39 | 308 | P5 |
| `R1_short_half / full` | 550 600.29 | 49.33 | 935 | P5 |
| `R1_short_half / month` | 504.62 | 8.08 | 10 | P5 |
| `R1_short_half / train_2022` | 22 245.10 | 43.95 | 210 | P5 |
| `R1_short_half / test_2022` | 870.89 | 20.27 | 125 | P5 |
| `R1_short_half / train_2023` | 38 607.01 | 43.95 | 337 | P5 |
| `R1_short_half / test_2023` | 1 433.00 | 33.49 | 150 | P5 |
| `R1_short_half / train_2024` | 106 462.89 | 43.95 | 489 | P5 |
| `R1_short_half / test_2024` | 1 156.36 | 49.33 | 159 | P5 |
| `R1_short_half / train_2025` | 246 218.22 | 49.33 | 648 | P5 |
| `R1_short_half / test_2025` | 897.55 | 41.44 | 162 | P5 |
| `R1_short_half / train_2026` | 441 984.29 | 49.33 | 810 | P5 |
| `R1_short_half / test_2026` | 627.12 | 41.12 | 124 | P5 |
| `R2_h1weight_0.25 / selection` | 147 088.64 | 51.04 | 630 | P6 |
| `R2_h1weight_0.25 / verification` | 2 374.00 | 48.79 | 305 | P6 |
| `R2_h1weight_0.25 / verification_double` | 1 796.72 | 51.29 | 305 | P6 |
| `R2_h1weight_0.25 / verification_delay` | 1 940.94 | 46.43 | 308 | P6 |
| `R2_h1weight_0.25 / full` | 698 375.80 | 51.04 | 935 | P6 |
| `R2_h1weight_0.25 / month` | 537.64 | 14.77 | 10 | P6 |
| `R2_h1weight_0.25 / train_2022` | 23 952.33 | 45.55 | 210 | P6 |
| `R2_h1weight_0.25 / test_2022` | 1 075.03 | 27.99 | 125 | P6 |
| `R2_h1weight_0.25 / train_2023` | 51 066.39 | 45.55 | 337 | P6 |
| `R2_h1weight_0.25 / test_2023` | 1 516.35 | 36.89 | 150 | P6 |
| `R2_h1weight_0.25 / train_2024` | 143 992.36 | 45.55 | 489 | P6 |
| `R2_h1weight_0.25 / test_2024` | 1 128.73 | 51.04 | 159 | P6 |
| `R2_h1weight_0.25 / train_2025` | 325 056.06 | 51.04 | 648 | P6 |
| `R2_h1weight_0.25 / test_2025` | 817.34 | 43.32 | 162 | P6 |
| `R2_h1weight_0.25 / train_2026` | 531 360.09 | 51.04 | 810 | P6 |
| `R2_h1weight_0.25 / test_2026` | 666.23 | 48.79 | 124 | P6 |
| `R2_h1weight_0.75 / selection` | 139 579.87 | 51.18 | 566 | P7 |
| `R2_h1weight_0.75 / verification` | 1 866.59 | 49.01 | 277 | P7 |
| `R2_h1weight_0.75 / verification_double` | 1 442.87 | 53.16 | 277 | P7 |
| `R2_h1weight_0.75 / verification_delay` | 1 620.24 | 46.63 | 280 | P7 |
| `R2_h1weight_0.75 / full` | 521 076.05 | 51.18 | 843 | P7 |
| `R2_h1weight_0.75 / month` | 537.64 | 14.77 | 10 | P7 |
| `R2_h1weight_0.75 / train_2022` | 23 501.81 | 45.55 | 191 | P7 |
| `R2_h1weight_0.75 / test_2022` | 981.63 | 26.99 | 109 | P7 |
| `R2_h1weight_0.75 / train_2023` | 45 738.35 | 45.55 | 302 | P7 |
| `R2_h1weight_0.75 / test_2023` | 1 656.24 | 35.04 | 137 | P7 |
| `R2_h1weight_0.75 / train_2024` | 141 140.64 | 45.55 | 441 | P7 |
| `R2_h1weight_0.75 / test_2024` | 1 077.15 | 51.18 | 140 | P7 |
| `R2_h1weight_0.75 / train_2025` | 304 058.22 | 51.18 | 581 | P7 |
| `R2_h1weight_0.75 / test_2025` | 739.18 | 42.38 | 143 | P7 |
| `R2_h1weight_0.75 / train_2026` | 449 509.14 | 51.18 | 724 | P7 |
| `R2_h1weight_0.75 / test_2026` | 587.60 | 49.01 | 118 | P7 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="breakout"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=0.5; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.25; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.75; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v4-2026-12-03\02-runs-extended.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 32.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `R3_universe9 / selection` | 242 065.86 | 52.79 | 743 | P1 |
| `R3_universe9 / verification` | 983.43 | 47.97 | 339 | P1 |
| `R3_universe9 / verification_double` | 735.71 | 52.30 | 340 | P1 |
| `R3_universe9 / verification_delay` | 955.99 | 46.80 | 343 | P1 |
| `R3_universe9 / full` | 476 109.04 | 52.79 | 1 082 | P1 |
| `R3_universe9 / month` | 553.51 | 19.84 | 16 | P1 |
| `R3_universe9 / train_2022` | 77 369.43 | 47.14 | 262 | P1 |
| `R3_universe9 / test_2022` | 787.24 | 32.65 | 143 | P1 |
| `R3_universe9 / train_2023` | 120 788.13 | 47.14 | 407 | P1 |
| `R3_universe9 / test_2023` | 1 020.72 | 41.93 | 176 | P1 |
| `R3_universe9 / train_2024` | 224 316.47 | 47.14 | 586 | P1 |
| `R3_universe9 / test_2024` | 804.39 | 52.79 | 179 | P1 |
| `R3_universe9 / train_2025` | 360 877.48 | 52.79 | 765 | P1 |
| `R3_universe9 / test_2025` | 839.37 | 45.27 | 160 | P1 |
| `R3_universe9 / train_2026` | 594 449.97 | 52.79 | 926 | P1 |
| `R3_universe9 / test_2026` | 443.74 | 47.97 | 152 | P1 |
| `R3_universe9_4slots_r1.5 / selection` | 152 669.51 | 52.55 | 949 | P2 |
| `R3_universe9_4slots_r1.5 / verification` | 1 007.09 | 44.63 | 432 | P2 |
| `R3_universe9_4slots_r1.5 / verification_double` | 772.56 | 49.06 | 434 | P2 |
| `R3_universe9_4slots_r1.5 / verification_delay` | 893.01 | 43.42 | 438 | P2 |
| `R3_universe9_4slots_r1.5 / full` | 307 502.71 | 52.55 | 1 381 | P2 |
| `R3_universe9_4slots_r1.5 / month` | 564.08 | 18.60 | 21 | P2 |
| `R3_universe9_4slots_r1.5 / train_2022` | 40 738.35 | 40.72 | 336 | P2 |
| `R3_universe9_4slots_r1.5 / test_2022` | 798.56 | 33.69 | 186 | P2 |
| `R3_universe9_4slots_r1.5 / train_2023` | 63 674.94 | 40.72 | 526 | P2 |
| `R3_universe9_4slots_r1.5 / test_2023` | 1 129.99 | 44.62 | 223 | P2 |
| `R3_universe9_4slots_r1.5 / train_2024` | 134 876.82 | 44.62 | 752 | P2 |
| `R3_universe9_4slots_r1.5 / test_2024` | 875.42 | 52.55 | 223 | P2 |
| `R3_universe9_4slots_r1.5 / train_2025` | 236 147.00 | 52.55 | 975 | P2 |
| `R3_universe9_4slots_r1.5 / test_2025` | 706.66 | 42.10 | 211 | P2 |
| `R3_universe9_4slots_r1.5 / train_2026` | 323 665.12 | 52.55 | 1 188 | P2 |
| `R3_universe9_4slots_r1.5 / test_2026` | 518.68 | 44.63 | 188 | P2 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=4; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.0075; risk4=0.015; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### opti-v4-2026-12-03\03-decision.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 54.

Périodes exactes : non extraites automatiquement.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `summary / opti_v2 / selection` | 147 088.64 | — | — | P1 |
| `summary / opti_v2 / verification` | 2 374.00 | — | — | P1 |
| `summary / opti_v2 / verification_double` | 1 796.72 | — | — | P1 |
| `summary / opti_v2 / verification_delay` | 1 940.94 | — | — | P1 |
| `summary / opti_v2 / full` | 698 375.80 | — | — | P1 |
| `summary / opti_v2 / month` | 537.64 | — | — | P1 |
| `summary / R1_stop1.5 / selection` | 209 606.32 | — | — | P2 |
| `summary / R1_stop1.5 / verification` | 2 707.01 | — | — | P2 |
| `summary / R1_stop1.5 / verification_double` | 1 612.68 | — | — | P2 |
| `summary / R1_stop1.5 / verification_delay` | 2 303.99 | — | — | P2 |
| `summary / R1_stop1.5 / full` | 1 134 814.10 | — | — | P2 |
| `summary / R1_stop1.5 / month` | 567.62 | — | — | P2 |
| `summary / R1_rank_breakout / selection` | 180 087.57 | — | — | P3 |
| `summary / R1_rank_breakout / verification` | 2 082.63 | — | — | P3 |
| `summary / R1_rank_breakout / verification_double` | 1 573.57 | — | — | P3 |
| `summary / R1_rank_breakout / verification_delay` | 1 687.75 | — | — | P3 |
| `summary / R1_rank_breakout / full` | 750 111.52 | — | — | P3 |
| `summary / R1_rank_breakout / month` | 544.56 | — | — | P3 |
| `summary / R1_trail4_15 / selection` | 175 050.29 | — | — | P4 |
| `summary / R1_trail4_15 / verification` | 2 133.40 | — | — | P4 |
| `summary / R1_trail4_15 / verification_double` | 1 568.82 | — | — | P4 |
| `summary / R1_trail4_15 / verification_delay` | 2 151.75 | — | — | P4 |
| `summary / R1_trail4_15 / full` | 746 905.17 | — | — | P4 |
| `summary / R1_trail4_15 / month` | 534.21 | — | — | P4 |
| `summary / R1_short_half / selection` | 109 054.85 | — | — | P5 |
| `summary / R1_short_half / verification` | 2 524.42 | — | — | P5 |
| `summary / R1_short_half / verification_double` | 2 024.09 | — | — | P5 |
| `summary / R1_short_half / verification_delay` | 2 123.75 | — | — | P5 |
| `summary / R1_short_half / full` | 550 600.29 | — | — | P5 |
| `summary / R1_short_half / month` | 504.62 | — | — | P5 |
| `summary / R2_h1weight_0.25 / selection` | 147 088.64 | — | — | P6 |
| `summary / R2_h1weight_0.25 / verification` | 2 374.00 | — | — | P6 |
| `summary / R2_h1weight_0.25 / verification_double` | 1 796.72 | — | — | P6 |
| `summary / R2_h1weight_0.25 / verification_delay` | 1 940.94 | — | — | P6 |
| `summary / R2_h1weight_0.25 / full` | 698 375.80 | — | — | P6 |
| `summary / R2_h1weight_0.25 / month` | 537.64 | — | — | P6 |
| `summary / R2_h1weight_0.75 / selection` | 139 579.87 | — | — | P7 |
| `summary / R2_h1weight_0.75 / verification` | 1 866.59 | — | — | P7 |
| `summary / R2_h1weight_0.75 / verification_double` | 1 442.87 | — | — | P7 |
| `summary / R2_h1weight_0.75 / verification_delay` | 1 620.24 | — | — | P7 |
| `summary / R2_h1weight_0.75 / full` | 521 076.05 | — | — | P7 |
| `summary / R2_h1weight_0.75 / month` | 537.64 | — | — | P7 |
| `summary / R3_universe9 / selection` | 242 065.86 | — | — | P1 |
| `summary / R3_universe9 / verification` | 983.43 | — | — | P1 |
| `summary / R3_universe9 / verification_double` | 735.71 | — | — | P1 |
| `summary / R3_universe9 / verification_delay` | 955.99 | — | — | P1 |
| `summary / R3_universe9 / full` | 476 109.04 | — | — | P1 |
| `summary / R3_universe9 / month` | 553.51 | — | — | P1 |
| `summary / R3_universe9_4slots_r1.5 / selection` | 152 669.51 | — | — | P8 |
| `summary / R3_universe9_4slots_r1.5 / verification` | 1 007.09 | — | — | P8 |
| `summary / R3_universe9_4slots_r1.5 / verification_double` | 772.56 | — | — | P8 |
| `summary / R3_universe9_4slots_r1.5 / verification_delay` | 893.01 | — | — | P8 |
| `summary / R3_universe9_4slots_r1.5 / full` | 307 502.71 | — | — | P8 |
| `summary / R3_universe9_4slots_r1.5 / month` | 564.08 | — | — | P8 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="breakout"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=0.5; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.25; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.75; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P8` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=4; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.0075; risk4=0.015; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### other-markets-2026-11-16\results.json

Source locale sous `research\results` ; unité des capitaux : USD.
Résultats enregistrés dans cet index : 62.

Repères de période : training : 2007-01-01 à 2019-01-01 ; comparison : 2019-11-05 à 2026-11-16 ; Bornes enregistrées dans les résultats : 2007-05-02 à 2019-01-01 (endExclusive); 2019-11-05 à 2026-11-16 (endExclusive); 2022-01-01 à 2026-11-16 (endExclusive); 2024-01-01 à 2026-11-16 (endExclusive); 2025-01-01 à 2026-11-16 (endExclusive); 2026-01-01 à 2026-11-16 (endExclusive).

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `training / breakout55_20_long__exposure1x` | 790.96 | 16.45 | 182 | P1 |
| `training / breakout55_20_long__exposure2x` | 700.96 | 41.15 | 194 | P2 |
| `training / breakout55_20_long__exposure5x` | 417.36 | 73.19 | 195 | P3 |
| `training / breakout55_20_both__exposure1x` | 678.37 | 25.84 | 268 | P4 |
| `training / breakout55_20_both__exposure2x` | 664.18 | 48.14 | 286 | P5 |
| `training / breakout55_20_both__exposure5x` | 281.82 | 86.26 | 281 | P6 |
| `training / breakout20_10_both__exposure1x` | 366.29 | 44.71 | 520 | P7 |
| `training / breakout20_10_both__exposure2x` | 171.83 | 77.31 | 538 | P8 |
| `training / breakout20_10_both__exposure5x` | 34.83 | 96.08 | 538 | P9 |
| `training / rotation126_top2_long__exposure1x` | 1 335.08 | 18.31 | 270 | P10 |
| `training / rotation126_top2_long__exposure2x` | 1 798.56 | 36.06 | 270 | P11 |
| `training / rotation126_top2_long__exposure5x` | 881.51 | 83.16 | 270 | P12 |
| `training / trend252_vol_both__exposure1x` | 570.49 | 8.40 | 1 120 | P13 |
| `training / trend252_vol_both__exposure2x` | 597.87 | 16.42 | 1 120 | P14 |
| `training / trend252_vol_both__exposure5x` | 538.30 | 26.63 | 1 120 | P15 |
| `training / dip_rsi2_long__exposure1x` | 585.05 | 10.21 | 578 | P16 |
| `training / dip_rsi2_long__exposure2x` | 581.70 | 20.92 | 593 | P17 |
| `training / dip_rsi2_long__exposure5x` | 382.06 | 54.07 | 625 | P18 |
| `full / breakout55_20_long__exposure1x` | 1 013.15 | 22.42 | 109 | P1 |
| `full / breakout55_20_long__exposure2x` | 1 526.65 | 34.61 | 122 | P2 |
| `full / breakout55_20_long__exposure5x` | 1 200.46 | 63.60 | 123 | P3 |
| `full / breakout55_20_both__exposure1x` | 716.90 | 29.20 | 187 | P4 |
| `full / breakout55_20_both__exposure2x` | 860.14 | 57.01 | 191 | P5 |
| `full / breakout55_20_both__exposure5x` | 494.52 | 85.18 | 192 | P6 |
| `full / breakout20_10_both__exposure1x` | 471.82 | 37.13 | 321 | P7 |
| `full / breakout20_10_both__exposure2x` | 305.12 | 70.13 | 329 | P8 |
| `full / breakout20_10_both__exposure5x` | 55.14 | 95.36 | 336 | P9 |
| `full / rotation126_top2_long__exposure1x` | 945.78 | 35.08 | 161 | P10 |
| `full / rotation126_top2_long__exposure2x` | 1 145.80 | 56.10 | 161 | P11 |
| `full / rotation126_top2_long__exposure5x` | 654.90 | 86.90 | 161 | P12 |
| `full / trend252_vol_both__exposure1x` | 594.55 | 8.05 | 680 | P13 |
| `full / trend252_vol_both__exposure2x` | 675.18 | 15.57 | 680 | P14 |
| `full / trend252_vol_both__exposure5x` | 701.46 | 22.84 | 680 | P15 |
| `full / dip_rsi2_long__exposure1x` | 521.07 | 17.04 | 403 | P16 |
| `full / dip_rsi2_long__exposure2x` | 485.75 | 34.78 | 405 | P17 |
| `full / dip_rsi2_long__exposure5x` | 423.65 | 59.51 | 427 | P18 |
| `full / hold_spy__exposure1x` | 1 353.02 | 33.71 | 1 | P19 |
| `full / hold_equal__exposure1x` | 1 136.02 | 24.57 | 8 | P20 |
| `stress / rotation126_top2_long__exposure2x / double_costs` | 913.04 | 56.87 | 161 | P21 |
| `stress / rotation126_top2_long__exposure2x / double_carry` | 865.37 | 56.81 | 161 | P22 |
| `stress / rotation126_top2_long__exposure2x / extra_session_delay` | 510.30 | 63.81 | 161 | P23 |
| `stress / rotation126_top2_long__exposure2x / minimum_commission_1usd` | 631.58 | 57.01 | 161 | P24 |
| `stress / rotation126_top2_long__exposure2x / combined` | 6.16 | 98.81 | 161 | P25 |
| `stress / breakout55_20_long__exposure2x / double_costs` | 1 326.35 | 34.70 | 123 | P26 |
| `stress / breakout55_20_long__exposure2x / double_carry` | 1 158.68 | 35.29 | 122 | P27 |
| `stress / breakout55_20_long__exposure2x / extra_session_delay` | 1 299.90 | 38.00 | 125 | P28 |
| `stress / breakout55_20_long__exposure2x / minimum_commission_1usd` | 1 168.14 | 34.83 | 122 | P29 |
| `stress / breakout55_20_long__exposure2x / combined` | 681.73 | 40.22 | 123 | P30 |
| `freshStarts / rotation126_top2_long__exposure2x / 2022` | 1 069.68 | 56.10 | 111 | P11 |
| `freshStarts / rotation126_top2_long__exposure2x / 2024` | 1 171.52 | 56.10 | 72 | P11 |
| `freshStarts / rotation126_top2_long__exposure2x / 2025` | 1 144.39 | 56.10 | 48 | P11 |
| `freshStarts / rotation126_top2_long__exposure2x / 2026` | 455.41 | 56.10 | 24 | P11 |
| `freshStarts / breakout55_20_long__exposure2x / 2022` | 1 055.20 | 34.61 | 78 | P2 |
| `freshStarts / breakout55_20_long__exposure2x / 2024` | 817.36 | 34.61 | 51 | P2 |
| `freshStarts / breakout55_20_long__exposure2x / 2025` | 974.12 | 34.63 | 30 | P2 |
| `freshStarts / breakout55_20_long__exposure2x / 2026` | 642.40 | 12.92 | 15 | P2 |
| `capital200 / rotation126_top2_long__exposure2x / nominal` | 458.32 | 56.10 | 161 | P11 |
| `capital200 / rotation126_top2_long__exposure2x / minimum_commission_1usd` | 2.79 | 98.63 | 103 | P24 |
| `capital200 / rotation126_top2_long__exposure2x / combined` | 3.00 | 98.50 | 70 | P25 |
| `capital200 / breakout55_20_long__exposure2x / nominal` | 610.28 | 34.61 | 120 | P2 |
| `capital200 / breakout55_20_long__exposure2x / minimum_commission_1usd` | 210.73 | 51.44 | 117 | P29 |
| `capital200 / breakout55_20_long__exposure2x / combined` | 119.52 | 60.80 | 118 | P30 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : borrow=0.08; delay=0; family="breakout55_20_long"; fee=0.0005; leverage=1; maintenance=0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P2` : borrow=0.08; delay=0; family="breakout55_20_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P3` : borrow=0.08; delay=0; family="breakout55_20_long"; fee=0.0005; leverage=5; maintenance=0.1; minimum_fee=0.0; minimum_order=5.0; profile="exposure5x"; risk=0.03; short_carry=0.03; slip=0.00025
- `P4` : borrow=0.08; delay=0; family="breakout55_20_both"; fee=0.0005; leverage=1; maintenance=0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P5` : borrow=0.08; delay=0; family="breakout55_20_both"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P6` : borrow=0.08; delay=0; family="breakout55_20_both"; fee=0.0005; leverage=5; maintenance=0.1; minimum_fee=0.0; minimum_order=5.0; profile="exposure5x"; risk=0.03; short_carry=0.03; slip=0.00025
- `P7` : borrow=0.08; delay=0; family="breakout20_10_both"; fee=0.0005; leverage=1; maintenance=0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P8` : borrow=0.08; delay=0; family="breakout20_10_both"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P9` : borrow=0.08; delay=0; family="breakout20_10_both"; fee=0.0005; leverage=5; maintenance=0.1; minimum_fee=0.0; minimum_order=5.0; profile="exposure5x"; risk=0.03; short_carry=0.03; slip=0.00025
- `P10` : borrow=0.08; delay=0; family="rotation126_top2_long"; fee=0.0005; leverage=1; maintenance=0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P11` : borrow=0.08; delay=0; family="rotation126_top2_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P12` : borrow=0.08; delay=0; family="rotation126_top2_long"; fee=0.0005; leverage=5; maintenance=0.1; minimum_fee=0.0; minimum_order=5.0; profile="exposure5x"; risk=0.03; short_carry=0.03; slip=0.00025
- `P13` : borrow=0.08; delay=0; family="trend252_vol_both"; fee=0.0005; leverage=1; maintenance=0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P14` : borrow=0.08; delay=0; family="trend252_vol_both"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P15` : borrow=0.08; delay=0; family="trend252_vol_both"; fee=0.0005; leverage=5; maintenance=0.1; minimum_fee=0.0; minimum_order=5.0; profile="exposure5x"; risk=0.03; short_carry=0.03; slip=0.00025
- `P16` : borrow=0.08; delay=0; family="dip_rsi2_long"; fee=0.0005; leverage=1; maintenance=0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P17` : borrow=0.08; delay=0; family="dip_rsi2_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P18` : borrow=0.08; delay=0; family="dip_rsi2_long"; fee=0.0005; leverage=5; maintenance=0.1; minimum_fee=0.0; minimum_order=5.0; profile="exposure5x"; risk=0.03; short_carry=0.03; slip=0.00025
- `P19` : borrow=0.08; delay=0; family="hold_spy"; fee=0.0005; leverage=1.0; maintenance=0.0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P20` : borrow=0.08; delay=0; family="hold_equal"; fee=0.0005; leverage=1.0; maintenance=0.0; minimum_fee=0.0; minimum_order=5.0; profile="exposure1x"; risk=0.01; short_carry=0.03; slip=0.00025
- `P21` : borrow=0.08; delay=0; family="rotation126_top2_long"; fee=0.001; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.0005
- `P22` : borrow=0.16; delay=0; family="rotation126_top2_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.06; slip=0.00025
- `P23` : borrow=0.08; delay=1; family="rotation126_top2_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P24` : borrow=0.08; delay=0; family="rotation126_top2_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=1; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P25` : borrow=0.16; delay=1; family="rotation126_top2_long"; fee=0.001; leverage=2; maintenance=0.25; minimum_fee=1; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.06; slip=0.0005
- `P26` : borrow=0.08; delay=0; family="breakout55_20_long"; fee=0.001; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.0005
- `P27` : borrow=0.16; delay=0; family="breakout55_20_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.06; slip=0.00025
- `P28` : borrow=0.08; delay=1; family="breakout55_20_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=0.0; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P29` : borrow=0.08; delay=0; family="breakout55_20_long"; fee=0.0005; leverage=2; maintenance=0.25; minimum_fee=1; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.03; slip=0.00025
- `P30` : borrow=0.16; delay=1; family="breakout55_20_long"; fee=0.001; leverage=2; maintenance=0.25; minimum_fee=1; minimum_order=5.0; profile="exposure2x"; risk=0.02; short_carry=0.06; slip=0.0005

### robustesse-300-320-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 140.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_double : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_delay : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_impact : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_impact : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; month : 2026-11-04T12:00:00+00:00 à 2026-12-02T00:00:00+00:00 ; annual_2020 : 2020-01-01T00:00:00+00:00 à 2021-01-01T00:00:00+00:00 ; annual_2021 : 2021-01-01T00:00:00+00:00 à 2022-01-01T00:00:00+00:00 ; annual_2022 : 2022-01-01T00:00:00+00:00 à 2023-01-01T00:00:00+00:00 ; annual_2023 : 2023-01-01T00:00:00+00:00 à 2024-01-01T00:00:00+00:00 ; annual_2024 : 2024-01-01T00:00:00+00:00 à 2025-01-01T00:00:00+00:00 ; annual_2025 : 2025-01-01T00:00:00+00:00 à 2026-01-01T00:00:00+00:00 ; annual_2026 : 2026-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; start_2020 : 2020-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; start_2022 : 2022-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; start_2024 : 2024-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; start_2025 : 2025-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference_2 / full` | 698 375.80 | 51.04 | 935 | P1 |
| `runs / reference_2 / full_double` | 337 234.82 | 55.34 | 935 | P1 |
| `runs / reference_2 / full_delay` | 527 249.40 | 46.43 | 944 | P1 |
| `runs / reference_2 / full_impact` | 469 890.11 | 53.24 | 936 | P1 |
| `runs / reference_2 / recent` | 2 374.00 | 48.79 | 305 | P1 |
| `runs / reference_2 / recent_double` | 1 796.72 | 51.29 | 305 | P1 |
| `runs / reference_2 / recent_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `runs / reference_2 / recent_impact` | 2 340.15 | 48.93 | 305 | P1 |
| `runs / reference_2 / month` | 537.64 | 14.77 | 10 | P1 |
| `runs / reference_2 / annual_2020` | 3 034.32 | 35.48 | 101 | P1 |
| `runs / reference_2 / annual_2021` | 3 621.66 | 45.55 | 101 | P1 |
| `runs / reference_2 / annual_2022` | 1 075.03 | 27.99 | 125 | P1 |
| `runs / reference_2 / annual_2023` | 1 516.35 | 36.89 | 150 | P1 |
| `runs / reference_2 / annual_2024` | 1 128.73 | 51.04 | 159 | P1 |
| `runs / reference_2 / annual_2025` | 817.34 | 43.32 | 162 | P1 |
| `runs / reference_2 / annual_2026` | 666.23 | 48.79 | 124 | P1 |
| `runs / reference_2 / start_2020` | 640 826.24 | 51.04 | 927 | P1 |
| `runs / reference_2 / start_2022` | 14 701.89 | 51.04 | 723 | P1 |
| `runs / reference_2 / start_2024` | 2 425.04 | 51.04 | 446 | P1 |
| `runs / reference_2 / start_2025` | 1 074.24 | 48.79 | 287 | P1 |
| `runs / reference_15 / full` | 1 134 814.10 | 54.13 | 1 003 | P2 |
| `runs / reference_15 / full_double` | 311 224.13 | 61.90 | 1 017 | P2 |
| `runs / reference_15 / full_delay` | 1 004 237.16 | 54.68 | 1 006 | P2 |
| `runs / reference_15 / full_impact` | 378 280.58 | 66.34 | 1 021 | P2 |
| `runs / reference_15 / recent` | 2 707.01 | 54.13 | 329 | P2 |
| `runs / reference_15 / recent_double` | 1 612.68 | 59.57 | 335 | P2 |
| `runs / reference_15 / recent_delay` | 2 303.99 | 54.68 | 336 | P2 |
| `runs / reference_15 / recent_impact` | 2 584.33 | 54.38 | 329 | P2 |
| `runs / reference_15 / month` | 567.62 | 17.20 | 10 | P2 |
| `runs / reference_15 / annual_2020` | 4 047.08 | 40.15 | 108 | P2 |
| `runs / reference_15 / annual_2021` | 4 035.86 | 47.25 | 117 | P2 |
| `runs / reference_15 / annual_2022` | 1 324.08 | 33.14 | 133 | P2 |
| `runs / reference_15 / annual_2023` | 1 234.20 | 48.06 | 157 | P2 |
| `runs / reference_15 / annual_2024` | 1 283.90 | 53.75 | 167 | P2 |
| `runs / reference_15 / annual_2025` | 868.61 | 49.60 | 176 | P2 |
| `runs / reference_15 / annual_2026` | 584.98 | 54.13 | 133 | P2 |
| `runs / reference_15 / start_2020` | 1 003 530.12 | 54.13 | 995 | P2 |
| `runs / reference_15 / start_2022` | 15 454.55 | 54.13 | 769 | P2 |
| `runs / reference_15 / start_2024` | 2 579.78 | 54.13 | 477 | P2 |
| `runs / reference_15 / start_2025` | 1 004.67 | 54.13 | 310 | P2 |
| `runs / entry300 / full` | 1 339 651.06 | 53.58 | 950 | P3 |
| `runs / entry300 / full_double` | 382 424.47 | 60.30 | 963 | P3 |
| `runs / entry300 / full_delay` | 1 188 888.51 | 54.13 | 948 | P3 |
| `runs / entry300 / full_impact` | 428 226.02 | 63.18 | 968 | P3 |
| `runs / entry300 / recent` | 2 742.61 | 53.58 | 313 | P3 |
| `runs / entry300 / recent_double` | 1 699.32 | 56.66 | 319 | P3 |
| `runs / entry300 / recent_delay` | 2 435.41 | 54.13 | 317 | P3 |
| `runs / entry300 / recent_impact` | 2 621.18 | 53.78 | 313 | P3 |
| `runs / entry300 / month` | 567.62 | 17.20 | 10 | P3 |
| `runs / entry300 / annual_2020` | 4 155.50 | 40.15 | 99 | P3 |
| `runs / entry300 / annual_2021` | 4 271.73 | 46.50 | 109 | P3 |
| `runs / entry300 / annual_2022` | 1 408.95 | 30.90 | 125 | P3 |
| `runs / entry300 / annual_2023` | 1 212.90 | 50.85 | 154 | P3 |
| `runs / entry300 / annual_2024` | 1 342.19 | 52.23 | 157 | P3 |
| `runs / entry300 / annual_2025` | 880.86 | 48.41 | 166 | P3 |
| `runs / entry300 / annual_2026` | 584.44 | 53.58 | 127 | P3 |
| `runs / entry300 / start_2020` | 1 184 669.97 | 53.58 | 942 | P3 |
| `runs / entry300 / start_2022` | 17 118.33 | 53.58 | 732 | P3 |
| `runs / entry300 / start_2024` | 2 732.37 | 53.58 | 451 | P3 |
| `runs / entry300 / start_2025` | 1 017.88 | 53.58 | 294 | P3 |
| `runs / entry320 / full` | 1 317 146.38 | 53.58 | 945 | P4 |
| `runs / entry320 / full_double` | 377 831.10 | 61.80 | 958 | P4 |
| `runs / entry320 / full_delay` | 1 089 645.14 | 54.13 | 946 | P4 |
| `runs / entry320 / full_impact` | 425 045.65 | 63.09 | 963 | P4 |
| `runs / entry320 / recent` | 2 776.39 | 53.58 | 312 | P4 |
| `runs / entry320 / recent_double` | 1 723.79 | 56.66 | 318 | P4 |
| `runs / entry320 / recent_delay` | 2 465.26 | 54.13 | 316 | P4 |
| `runs / entry320 / recent_impact` | 2 654.09 | 53.78 | 312 | P4 |
| `runs / entry320 / month` | 567.62 | 17.20 | 10 | P4 |
| `runs / entry320 / annual_2020` | 4 253.98 | 40.15 | 97 | P4 |
| `runs / entry320 / annual_2021` | 4 314.13 | 46.50 | 108 | P4 |
| `runs / entry320 / annual_2022` | 1 354.78 | 31.43 | 124 | P4 |
| `runs / entry320 / annual_2023` | 1 228.43 | 50.84 | 153 | P4 |
| `runs / entry320 / annual_2024` | 1 294.73 | 53.57 | 158 | P4 |
| `runs / entry320 / annual_2025` | 880.86 | 48.41 | 166 | P4 |
| `runs / entry320 / annual_2026` | 591.63 | 53.58 | 126 | P4 |
| `runs / entry320 / start_2020` | 1 164 768.80 | 53.58 | 937 | P4 |
| `runs / entry320 / start_2022` | 16 279.54 | 53.58 | 730 | P4 |
| `runs / entry320 / start_2024` | 2 668.22 | 53.58 | 451 | P4 |
| `runs / entry320 / start_2025` | 1 030.41 | 53.58 | 293 | P4 |
| `runs / exit16 / full` | 2 097 972.27 | 55.83 | 933 | P5 |
| `runs / exit16 / full_double` | 564 432.29 | 61.61 | 952 | P5 |
| `runs / exit16 / full_delay` | 1 367 185.66 | 55.65 | 951 | P5 |
| `runs / exit16 / full_impact` | 585 835.14 | 71.07 | 956 | P5 |
| `runs / exit16 / recent` | 2 748.72 | 55.83 | 313 | P5 |
| `runs / exit16 / recent_double` | 1 537.62 | 61.61 | 322 | P5 |
| `runs / exit16 / recent_delay` | 2 297.50 | 55.65 | 325 | P5 |
| `runs / exit16 / recent_impact` | 2 394.72 | 56.28 | 316 | P5 |
| `runs / exit16 / month` | 561.49 | 17.24 | 10 | P5 |
| `runs / exit16 / annual_2020` | 4 907.49 | 41.92 | 102 | P5 |
| `runs / exit16 / annual_2021` | 3 766.71 | 48.21 | 106 | P5 |
| `runs / exit16 / annual_2022` | 1 269.19 | 31.47 | 127 | P5 |
| `runs / exit16 / annual_2023` | 1 751.98 | 43.80 | 134 | P5 |
| `runs / exit16 / annual_2024` | 1 861.33 | 53.09 | 155 | P5 |
| `runs / exit16 / annual_2025` | 810.53 | 50.84 | 168 | P5 |
| `runs / exit16 / annual_2026` | 473.76 | 55.83 | 128 | P5 |
| `runs / exit16 / start_2020` | 1 867 948.39 | 55.83 | 925 | P5 |
| `runs / exit16 / start_2022` | 22 313.81 | 55.83 | 716 | P5 |
| `runs / exit16 / start_2024` | 2 826.38 | 55.83 | 452 | P5 |
| `runs / exit16 / start_2025` | 759.24 | 55.83 | 297 | P5 |
| `runs / entry300_exit16 / full` | 2 178 376.76 | 53.83 | 881 | P6 |
| `runs / entry300_exit16 / full_double` | 629 159.54 | 62.61 | 898 | P6 |
| `runs / entry300_exit16 / full_delay` | 1 446 093.36 | 55.03 | 888 | P6 |
| `runs / entry300_exit16 / full_impact` | 614 892.97 | 71.47 | 903 | P6 |
| `runs / entry300_exit16 / recent` | 2 639.91 | 53.83 | 296 | P6 |
| `runs / entry300_exit16 / recent_double` | 1 555.39 | 62.61 | 304 | P6 |
| `runs / entry300_exit16 / recent_delay` | 2 282.32 | 55.03 | 305 | P6 |
| `runs / entry300_exit16 / recent_impact` | 2 303.94 | 54.03 | 299 | P6 |
| `runs / entry300_exit16 / month` | 561.49 | 17.24 | 10 | P6 |
| `runs / entry300_exit16 / annual_2020` | 4 850.62 | 41.92 | 94 | P6 |
| `runs / entry300_exit16 / annual_2021` | 3 917.65 | 47.21 | 100 | P6 |
| `runs / entry300_exit16 / annual_2022` | 1 362.09 | 29.20 | 118 | P6 |
| `runs / entry300_exit16 / annual_2023` | 1 680.04 | 44.39 | 131 | P6 |
| `runs / entry300_exit16 / annual_2024` | 1 946.98 | 51.51 | 145 | P6 |
| `runs / entry300_exit16 / annual_2025` | 789.24 | 49.67 | 156 | P6 |
| `runs / entry300_exit16 / annual_2026` | 467.28 | 53.83 | 123 | P6 |
| `runs / entry300_exit16 / start_2020` | 1 939 537.25 | 53.83 | 873 | P6 |
| `runs / entry300_exit16 / start_2022` | 23 071.04 | 53.83 | 677 | P6 |
| `runs / entry300_exit16 / start_2024` | 2 839.40 | 53.83 | 425 | P6 |
| `runs / entry300_exit16 / start_2025` | 729.18 | 53.83 | 280 | P6 |
| `runs / entry320_exit16 / full` | 2 142 988.61 | 53.83 | 876 | P7 |
| `runs / entry320_exit16 / full_double` | 622 004.36 | 62.61 | 893 | P7 |
| `runs / entry320_exit16 / full_delay` | 1 292 398.93 | 55.03 | 886 | P7 |
| `runs / entry320_exit16 / full_impact` | 611 358.06 | 71.36 | 898 | P7 |
| `runs / entry320_exit16 / recent` | 2 672.63 | 53.83 | 295 | P7 |
| `runs / entry320_exit16 / recent_double` | 1 577.92 | 62.61 | 303 | P7 |
| `runs / entry320_exit16 / recent_delay` | 2 310.62 | 55.03 | 304 | P7 |
| `runs / entry320_exit16 / recent_impact` | 2 333.02 | 54.03 | 298 | P7 |
| `runs / entry320_exit16 / month` | 561.49 | 17.24 | 10 | P7 |
| `runs / entry320_exit16 / annual_2020` | 4 967.72 | 41.92 | 92 | P7 |
| `runs / entry320_exit16 / annual_2021` | 3 956.54 | 47.21 | 99 | P7 |
| `runs / entry320_exit16 / annual_2022` | 1 310.01 | 29.74 | 117 | P7 |
| `runs / entry320_exit16 / annual_2023` | 1 701.56 | 44.39 | 130 | P7 |
| `runs / entry320_exit16 / annual_2024` | 1 877.82 | 53.24 | 146 | P7 |
| `runs / entry320_exit16 / annual_2025` | 789.24 | 49.67 | 156 | P7 |
| `runs / entry320_exit16 / annual_2026` | 473.07 | 53.83 | 122 | P7 |
| `runs / entry320_exit16 / start_2020` | 1 908 029.09 | 53.83 | 868 | P7 |
| `runs / entry320_exit16 / start_2022` | 21 943.48 | 53.83 | 675 | P7 |
| `runs / entry320_exit16 / start_2024` | 2 772.48 | 53.83 | 425 | P7 |
| `runs / entry320_exit16 / start_2025` | 738.22 | 53.83 | 279 | P7 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=300; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=320; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=16; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=300; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=16; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; btc_exempt=false; channel1=320; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=16; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### sma7-exit-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 24.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; november : 2026-11-04T12:00:00+00:00 à fin des donnees.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference / selection` | 147 088.64 | 51.04 | 630 | P1 |
| `runs / reference / verification` | 2 374.00 | 48.79 | 305 | P1 |
| `runs / reference / verification_double` | 1 796.72 | 51.29 | 305 | P1 |
| `runs / reference / verification_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `runs / reference / full` | 698 375.80 | 51.04 | 935 | P1 |
| `runs / reference / november` | 537.64 | 14.77 | 10 | P1 |
| `runs / entry / selection` | 144 263.42 | 52.31 | 628 | P2 |
| `runs / entry / verification` | 2 247.97 | 48.19 | 302 | P2 |
| `runs / entry / verification_double` | 1 705.88 | 50.64 | 302 | P2 |
| `runs / entry / verification_delay` | 1 974.85 | 45.80 | 304 | P2 |
| `runs / entry / full` | 648 599.86 | 52.31 | 930 | P2 |
| `runs / entry / november` | 537.64 | 14.77 | 10 | P2 |
| `runs / exit / selection` | 17 913.85 | 36.01 | 811 | P3 |
| `runs / exit / verification` | 1 066.94 | 50.61 | 403 | P3 |
| `runs / exit / verification_double` | 736.21 | 55.75 | 403 | P3 |
| `runs / exit / verification_delay` | 1 090.71 | 46.02 | 402 | P3 |
| `runs / exit / full` | 38 226.01 | 50.61 | 1 214 | P3 |
| `runs / exit / november` | 566.31 | 14.41 | 17 | P3 |
| `runs / entry_exit / selection` | 17 913.85 | 36.01 | 811 | P4 |
| `runs / entry_exit / verification` | 1 066.94 | 50.61 | 403 | P4 |
| `runs / entry_exit / verification_double` | 736.21 | 55.75 | 403 | P4 |
| `runs / entry_exit / verification_delay` | 1 090.71 | 46.02 | 402 | P4 |
| `runs / entry_exit / full` | 38 226.01 | 50.61 | 1 214 | P4 |
| `runs / entry_exit / november` | 566.31 | 14.41 | 17 | P4 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : Optimise 2 ATR: entree cassure, sortie canal 4H 10 bougies et 1H 40 bougies.
- `P2` : Filtre d entree SMA7 4H aux signaux 4H et 1H, identique a la precedente etude.
- `P3` : Remplace la sortie canal du livre 4H par cloture sous SMA7 pour LONG, au-dessus pour SHORT. Declenchement a la cloture 4H, execution au prochain prix horaire. Stop initial 2 ATR et sortie 1H inchanges; renfort 1H non ferme automatiquement.
- `P4` : Deux regles combinees.

### sma7-filter-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 12.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; verification : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; verification_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; november : 2026-11-04T12:00:00+00:00 à fin des donnees.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference / selection` | 147 088.64 | 51.04 | 630 | P1 |
| `runs / reference / verification` | 2 374.00 | 48.79 | 305 | P1 |
| `runs / reference / verification_double` | 1 796.72 | 51.29 | 305 | P1 |
| `runs / reference / verification_delay` | 1 940.94 | 46.43 | 308 | P1 |
| `runs / reference / full` | 698 375.80 | 51.04 | 935 | P1 |
| `runs / reference / november` | 537.64 | 14.77 | 10 | P1 |
| `runs / sma7_4h / selection` | 144 263.42 | 52.31 | 628 | P2 |
| `runs / sma7_4h / verification` | 2 247.97 | 48.19 | 302 | P2 |
| `runs / sma7_4h / verification_double` | 1 705.88 | 50.64 | 302 | P2 |
| `runs / sma7_4h / verification_delay` | 1 974.85 | 45.80 | 304 | P2 |
| `runs / sma7_4h / full` | 648 599.86 | 52.31 | 930 | P2 |
| `runs / sma7_4h / november` | 537.64 | 14.77 | 10 | P2 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : SMA(7) des clotures 4H du symbole; derniere bougie terminee au signal 4H ou 1H; LONG si cloture > SMA, SHORT si cloture < SMA; egalite ou absence rejetee.

### spot-rotation-2026-11-16\results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 32.

Repères de période : Bornes enregistrées dans les résultats : 2019-11-05 à 2026-11-16 (endExclusive); 2022-01-01 à 2026-11-16 (endExclusive); 2024-01-01 à 2026-11-16 (endExclusive); 2025-01-01 à 2026-11-16 (endExclusive); 2026-01-01 à 2026-11-16 (endExclusive).

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `full / 200 / rotation_btc_filter_0` | 8.20 | 98.08 | — | P1 |
| `full / 200 / rotation_btc_filter_1` | 33.05 | 87.37 | — | P2 |
| `full / 200 / hold_BTCUSDT` | 1 387.40 | 76.63 | — | P3 |
| `full / 200 / hold_ETHUSDT` | 1 970.66 | 79.30 | — | P4 |
| `full / 500 / rotation_btc_filter_0` | 11.62 | 98.95 | — | P1 |
| `full / 500 / rotation_btc_filter_1` | 72.04 | 89.08 | — | P2 |
| `full / 500 / hold_BTCUSDT` | 3 468.51 | 76.63 | — | P3 |
| `full / 500 / hold_ETHUSDT` | 4 926.64 | 79.30 | — | P4 |
| `stress / rotation_btc_filter_0 / 200 / double_costs` | 11.14 | 97.11 | — | P5 |
| `stress / rotation_btc_filter_0 / 200 / delay1d` | 6.76 | 97.92 | — | P6 |
| `stress / rotation_btc_filter_0 / 200 / min_order10` | 9.25 | 98.00 | — | P7 |
| `stress / rotation_btc_filter_0 / 200 / combined` | 28.79 | 89.68 | — | P8 |
| `stress / rotation_btc_filter_0 / 500 / double_costs` | 9.92 | 98.96 | — | P5 |
| `stress / rotation_btc_filter_0 / 500 / delay1d` | 11.90 | 98.58 | — | P6 |
| `stress / rotation_btc_filter_0 / 500 / min_order10` | 23.07 | 98.03 | — | P7 |
| `stress / rotation_btc_filter_0 / 500 / combined` | 10.25 | 98.53 | — | P8 |
| `stress / rotation_btc_filter_1 / 200 / double_costs` | 25.86 | 89.85 | — | P9 |
| `stress / rotation_btc_filter_1 / 200 / delay1d` | 21.91 | 92.82 | — | P10 |
| `stress / rotation_btc_filter_1 / 200 / min_order10` | 39.24 | 86.65 | — | P11 |
| `stress / rotation_btc_filter_1 / 200 / combined` | 16.03 | 94.15 | — | P12 |
| `stress / rotation_btc_filter_1 / 500 / double_costs` | 59.02 | 90.73 | — | P9 |
| `stress / rotation_btc_filter_1 / 500 / delay1d` | 49.61 | 93.02 | — | P10 |
| `stress / rotation_btc_filter_1 / 500 / min_order10` | 79.41 | 88.26 | — | P11 |
| `stress / rotation_btc_filter_1 / 500 / combined` | 43.55 | 93.56 | — | P12 |
| `freshStarts500 / rotation_btc_filter_0 / 2022` | 10.39 | 97.99 | — | P1 |
| `freshStarts500 / rotation_btc_filter_0 / 2024` | 18.17 | 98.32 | — | P1 |
| `freshStarts500 / rotation_btc_filter_0 / 2025` | 30.06 | 96.09 | — | P1 |
| `freshStarts500 / rotation_btc_filter_0 / 2026` | 41.78 | 92.17 | — | P1 |
| `freshStarts500 / rotation_btc_filter_1 / 2022` | 124.48 | 87.58 | — | P2 |
| `freshStarts500 / rotation_btc_filter_1 / 2024` | 133.36 | 87.65 | — | P2 |
| `freshStarts500 / rotation_btc_filter_1 / 2025` | 246.47 | 67.95 | — | P2 |
| `freshStarts500 / rotation_btc_filter_1 / 2026` | 235.37 | 54.60 | — | P2 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : benchmark=""; btc_filter=false; delay=0; fee=0.001; minimum_order=5.0; slip=0.0005
- `P2` : benchmark=""; btc_filter=true; delay=0; fee=0.001; minimum_order=5.0; slip=0.0005
- `P3` : benchmark="BTCUSDT"; btc_filter=false; delay=0; fee=0.001; minimum_order=5.0; slip=0.0005
- `P4` : benchmark="ETHUSDT"; btc_filter=false; delay=0; fee=0.001; minimum_order=5.0; slip=0.0005
- `P5` : benchmark=""; btc_filter=false; delay=0; fee=0.002; minimum_order=5.0; slip=0.001
- `P6` : benchmark=""; btc_filter=false; delay=1; fee=0.001; minimum_order=5.0; slip=0.0005
- `P7` : benchmark=""; btc_filter=false; delay=0; fee=0.001; minimum_order=10; slip=0.0005
- `P8` : benchmark=""; btc_filter=false; delay=1; fee=0.002; minimum_order=10; slip=0.001
- `P9` : benchmark=""; btc_filter=true; delay=0; fee=0.002; minimum_order=5.0; slip=0.001
- `P10` : benchmark=""; btc_filter=true; delay=1; fee=0.001; minimum_order=5.0; slip=0.0005
- `P11` : benchmark=""; btc_filter=true; delay=0; fee=0.001; minimum_order=10; slip=0.0005
- `P12` : benchmark=""; btc_filter=true; delay=1; fee=0.002; minimum_order=10; slip=0.001

### voisinage-15atr-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 205.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; selection : 1970-01-01T00:00:00+00:00 à 2024-11-01T00:00:00+00:00 ; recent : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference_15 / full` | 1 134 814.10 | 54.13 | 1 003 | P1 |
| `runs / reference_15 / selection` | 209 606.32 | 53.75 | 674 | P1 |
| `runs / reference_15 / recent` | 2 707.01 | 54.13 | 329 | P1 |
| `runs / reference_15 / recent_double` | 1 612.68 | 59.57 | 335 | P1 |
| `runs / reference_15 / recent_delay` | 2 303.99 | 54.68 | 336 | P1 |
| `runs / reference_2 / full` | 698 375.80 | 51.04 | 935 | P2 |
| `runs / reference_2 / selection` | 147 088.64 | 51.04 | 630 | P2 |
| `runs / reference_2 / recent` | 2 374.00 | 48.79 | 305 | P2 |
| `runs / reference_2 / recent_double` | 1 796.72 | 51.29 | 305 | P2 |
| `runs / reference_2 / recent_delay` | 1 940.94 | 46.43 | 308 | P2 |
| `runs / exit4_12 / full` | 1 154 428.98 | 57.26 | 976 | P3 |
| `runs / exit4_12 / selection` | 252 595.01 | 57.26 | 653 | P3 |
| `runs / exit4_12 / recent` | 2 285.14 | 54.21 | 323 | P3 |
| `runs / exit4_12 / recent_double` | 1 405.48 | 58.01 | 328 | P3 |
| `runs / exit4_12 / recent_delay` | 2 103.79 | 54.39 | 329 | P3 |
| `runs / exit4_14 / full` | 1 308 332.59 | 54.21 | 959 | P4 |
| `runs / exit4_14 / selection` | 330 980.06 | 50.48 | 636 | P4 |
| `runs / exit4_14 / recent` | 1 976.45 | 54.21 | 323 | P4 |
| `runs / exit4_14 / recent_double` | 1 215.97 | 58.70 | 328 | P4 |
| `runs / exit4_14 / recent_delay` | 1 813.85 | 54.39 | 329 | P4 |
| `runs / exit4_15 / full` | 1 476 646.09 | 54.27 | 946 | P5 |
| `runs / exit4_15 / selection` | 281 153.48 | 51.50 | 627 | P5 |
| `runs / exit4_15 / recent` | 2 626.05 | 54.27 | 319 | P5 |
| `runs / exit4_15 / recent_double` | 1 624.83 | 59.54 | 324 | P5 |
| `runs / exit4_15 / recent_delay` | 2 447.33 | 55.03 | 326 | P5 |
| `runs / exit4_16 / full` | 2 097 972.27 | 55.83 | 933 | P6 |
| `runs / exit4_16 / selection` | 387 987.11 | 52.67 | 619 | P6 |
| `runs / exit4_16 / recent` | 2 748.72 | 55.83 | 313 | P6 |
| `runs / exit4_16 / recent_double` | 1 537.62 | 61.61 | 322 | P6 |
| `runs / exit4_16 / recent_delay` | 2 297.50 | 55.65 | 325 | P6 |
| `runs / exit4_18 / full` | 1 302 503.79 | 57.01 | 926 | P7 |
| `runs / exit4_18 / selection` | 282 419.84 | 56.62 | 616 | P7 |
| `runs / exit4_18 / recent` | 2 344.40 | 56.96 | 309 | P7 |
| `runs / exit4_18 / recent_double` | 1 316.69 | 64.82 | 318 | P7 |
| `runs / exit4_18 / recent_delay` | 2 001.57 | 56.48 | 321 | P7 |
| `runs / exit4_20 / full` | 1 397 241.83 | 59.56 | 923 | P8 |
| `runs / exit4_20 / selection` | 298 593.44 | 58.47 | 614 | P8 |
| `runs / exit4_20 / recent` | 2 420.95 | 55.83 | 308 | P8 |
| `runs / exit4_20 / recent_double` | 1 362.05 | 65.27 | 317 | P8 |
| `runs / exit4_20 / recent_delay` | 2 116.77 | 53.97 | 319 | P8 |
| `runs / exit1_20 / full` | 473 370.79 | 54.13 | 1 034 | P9 |
| `runs / exit1_20 / selection` | 93 510.30 | 50.72 | 695 | P9 |
| `runs / exit1_20 / recent` | 2 531.12 | 54.13 | 339 | P9 |
| `runs / exit1_20 / recent_double` | 1 492.89 | 58.97 | 346 | P9 |
| `runs / exit1_20 / recent_delay` | 2 261.83 | 54.68 | 348 | P9 |
| `runs / exit1_30 / full` | 791 247.15 | 54.62 | 1 011 | P10 |
| `runs / exit1_30 / selection` | 132 732.26 | 54.62 | 682 | P10 |
| `runs / exit1_30 / recent` | 2 980.61 | 54.13 | 329 | P10 |
| `runs / exit1_30 / recent_double` | 1 803.08 | 59.33 | 335 | P10 |
| `runs / exit1_30 / recent_delay` | 2 581.47 | 54.68 | 336 | P10 |
| `runs / exit1_50 / full` | 1 169 910.69 | 54.77 | 991 | P11 |
| `runs / exit1_50 / selection` | 221 754.07 | 54.36 | 666 | P11 |
| `runs / exit1_50 / recent` | 2 637.86 | 54.77 | 325 | P11 |
| `runs / exit1_50 / recent_double` | 1 592.31 | 60.35 | 332 | P11 |
| `runs / exit1_50 / recent_delay` | 2 330.56 | 54.68 | 331 | P11 |
| `runs / exit1_60 / full` | 1 277 217.76 | 55.19 | 986 | P12 |
| `runs / exit1_60 / selection` | 246 192.39 | 51.38 | 662 | P12 |
| `runs / exit1_60 / recent` | 2 593.94 | 55.19 | 324 | P12 |
| `runs / exit1_60 / recent_double` | 1 567.92 | 60.71 | 331 | P12 |
| `runs / exit1_60 / recent_delay` | 2 378.74 | 55.34 | 330 | P12 |
| `runs / entry4_10 / full` | 1 085 057.86 | 59.54 | 1 094 | P13 |
| `runs / entry4_10 / selection` | 264 258.55 | 55.73 | 731 | P13 |
| `runs / entry4_10 / recent` | 2 053.02 | 59.54 | 363 | P13 |
| `runs / entry4_10 / recent_double` | 1 186.98 | 63.64 | 370 | P13 |
| `runs / entry4_10 / recent_delay` | 1 375.08 | 59.62 | 377 | P13 |
| `runs / entry4_15 / full` | 689 357.37 | 59.16 | 1 043 | P14 |
| `runs / entry4_15 / selection` | 243 499.25 | 56.59 | 692 | P14 |
| `runs / entry4_15 / recent` | 1 415.52 | 59.16 | 351 | P14 |
| `runs / entry4_15 / recent_double` | 823.08 | 64.71 | 357 | P14 |
| `runs / entry4_15 / recent_delay` | 1 588.11 | 60.77 | 357 | P14 |
| `runs / entry4_25 / full` | 1 133 720.06 | 58.45 | 982 | P15 |
| `runs / entry4_25 / selection` | 199 109.08 | 55.03 | 659 | P15 |
| `runs / entry4_25 / recent` | 2 846.98 | 58.45 | 323 | P15 |
| `runs / entry4_25 / recent_double` | 1 715.77 | 63.54 | 329 | P15 |
| `runs / entry4_25 / recent_delay` | 2 900.48 | 54.81 | 320 | P15 |
| `runs / entry4_30 / full` | 1 334 495.68 | 57.99 | 935 | P16 |
| `runs / entry4_30 / selection` | 220 405.74 | 57.99 | 629 | P16 |
| `runs / entry4_30 / recent` | 3 027.36 | 56.79 | 306 | P16 |
| `runs / entry4_30 / recent_double` | 1 829.83 | 61.29 | 313 | P16 |
| `runs / entry4_30 / recent_delay` | 2 920.77 | 56.52 | 306 | P16 |
| `runs / entry4_40 / full` | 787 272.37 | 62.88 | 902 | P17 |
| `runs / entry4_40 / selection` | 223 286.41 | 62.88 | 606 | P17 |
| `runs / entry4_40 / recent` | 1 762.92 | 57.71 | 296 | P17 |
| `runs / entry4_40 / recent_double` | 1 126.93 | 61.68 | 302 | P17 |
| `runs / entry4_40 / recent_delay` | 1 761.07 | 57.62 | 294 | P17 |
| `runs / entry1_80 / full` | 1 411 513.34 | 55.53 | 1 058 | P18 |
| `runs / entry1_80 / selection` | 282 139.50 | 55.53 | 710 | P18 |
| `runs / entry1_80 / recent` | 2 501.45 | 55.45 | 348 | P18 |
| `runs / entry1_80 / recent_double` | 1 455.87 | 61.19 | 354 | P18 |
| `runs / entry1_80 / recent_delay` | 2 271.06 | 54.32 | 351 | P18 |
| `runs / entry1_120 / full` | 1 331 314.73 | 54.30 | 1 024 | P19 |
| `runs / entry1_120 / selection` | 234 549.54 | 54.30 | 688 | P19 |
| `runs / entry1_120 / recent` | 2 838.02 | 54.13 | 336 | P19 |
| `runs / entry1_120 / recent_double` | 1 673.82 | 59.26 | 342 | P19 |
| `runs / entry1_120 / recent_delay` | 2 526.79 | 54.32 | 341 | P19 |
| `runs / entry1_200 / full` | 1 013 578.40 | 54.13 | 984 | P20 |
| `runs / entry1_200 / selection` | 193 172.16 | 52.12 | 663 | P20 |
| `runs / entry1_200 / recent` | 2 623.51 | 54.13 | 321 | P20 |
| `runs / entry1_200 / recent_double` | 1 625.52 | 58.51 | 326 | P20 |
| `runs / entry1_200 / recent_delay` | 2 256.90 | 54.68 | 327 | P20 |
| `runs / entry1_240 / full` | 1 167 335.17 | 54.13 | 970 | P21 |
| `runs / entry1_240 / selection` | 221 141.61 | 51.78 | 651 | P21 |
| `runs / entry1_240 / recent` | 2 639.34 | 54.13 | 319 | P21 |
| `runs / entry1_240 / recent_double` | 1 638.80 | 58.51 | 324 | P21 |
| `runs / entry1_240 / recent_delay` | 2 271.25 | 54.68 | 325 | P21 |
| `runs / entry1_280 / full` | 1 295 846.46 | 54.13 | 954 | P22 |
| `runs / entry1_280 / selection` | 236 768.64 | 52.23 | 640 | P22 |
| `runs / entry1_280 / recent` | 2 736.52 | 54.13 | 314 | P22 |
| `runs / entry1_280 / recent_double` | 1 692.07 | 57.25 | 320 | P22 |
| `runs / entry1_280 / recent_delay` | 2 380.50 | 54.68 | 319 | P22 |
| `runs / volume_1.5 / full` | 3 233 112.47 | 66.34 | 1 233 | P23 |
| `runs / volume_1.5 / selection` | 875 595.27 | 49.55 | 850 | P23 |
| `runs / volume_1.5 / recent` | 1 846.24 | 66.34 | 383 | P23 |
| `runs / volume_1.5 / recent_double` | 1 043.73 | 72.60 | 390 | P23 |
| `runs / volume_1.5 / recent_delay` | 1 610.46 | 66.73 | 382 | P23 |
| `runs / volume_1.75 / full` | 2 135 060.52 | 66.96 | 1 145 | P24 |
| `runs / volume_1.75 / selection` | 585 913.13 | 57.48 | 774 | P24 |
| `runs / volume_1.75 / recent` | 1 821.99 | 66.96 | 371 | P24 |
| `runs / volume_1.75 / recent_double` | 1 043.74 | 72.49 | 378 | P24 |
| `runs / volume_1.75 / recent_delay` | 1 734.96 | 67.41 | 371 | P24 |
| `runs / volume_2.25 / full` | 1 211 306.04 | 53.25 | 883 | P25 |
| `runs / volume_2.25 / selection` | 248 767.50 | 52.85 | 594 | P25 |
| `runs / volume_2.25 / recent` | 2 434.61 | 51.20 | 289 | P25 |
| `runs / volume_2.25 / recent_double` | 1 621.93 | 54.80 | 292 | P25 |
| `runs / volume_2.25 / recent_delay` | 1 881.83 | 51.72 | 291 | P25 |
| `runs / volume_2.5 / full` | 1 134 089.82 | 49.82 | 768 | P26 |
| `runs / volume_2.5 / selection` | 284 065.22 | 47.62 | 509 | P26 |
| `runs / volume_2.5 / recent` | 1 996.18 | 49.82 | 259 | P26 |
| `runs / volume_2.5 / recent_double` | 1 314.90 | 54.06 | 262 | P26 |
| `runs / volume_2.5 / recent_delay` | 1 790.94 | 48.07 | 262 | P26 |
| `runs / ema_200 / full` | 656 017.03 | 62.18 | 1 074 | P27 |
| `runs / ema_200 / selection` | 190 386.18 | 62.18 | 715 | P27 |
| `runs / ema_200 / recent` | 1 722.86 | 58.88 | 359 | P27 |
| `runs / ema_200 / recent_double` | 1 033.92 | 62.81 | 361 | P27 |
| `runs / ema_200 / recent_delay` | 1 250.76 | 58.57 | 368 | P27 |
| `runs / ema_250 / full` | 564 104.20 | 64.58 | 1 038 | P28 |
| `runs / ema_250 / selection` | 158 631.68 | 64.58 | 695 | P28 |
| `runs / ema_250 / recent` | 1 778.03 | 56.26 | 343 | P28 |
| `runs / ema_250 / recent_double` | 1 058.26 | 61.88 | 346 | P28 |
| `runs / ema_250 / recent_delay` | 1 473.87 | 56.10 | 352 | P28 |
| `runs / ema_350 / full` | 595 453.45 | 55.45 | 985 | P29 |
| `runs / ema_350 / selection` | 112 939.27 | 55.45 | 667 | P29 |
| `runs / ema_350 / recent` | 2 636.17 | 52.48 | 318 | P29 |
| `runs / ema_350 / recent_double` | 1 596.16 | 55.56 | 324 | P29 |
| `runs / ema_350 / recent_delay` | 2 381.34 | 52.13 | 323 | P29 |
| `runs / ema_400 / full` | 855 294.59 | 53.60 | 968 | P30 |
| `runs / ema_400 / selection` | 156 336.62 | 53.60 | 659 | P30 |
| `runs / ema_400 / recent` | 2 735.43 | 50.14 | 309 | P30 |
| `runs / ema_400 / recent_double` | 1 890.17 | 53.20 | 311 | P30 |
| `runs / ema_400 / recent_delay` | 2 315.48 | 49.92 | 316 | P30 |
| `runs / ema_450 / full` | 801 612.19 | 54.40 | 952 | P31 |
| `runs / ema_450 / selection` | 149 328.88 | 54.40 | 643 | P31 |
| `runs / ema_450 / recent` | 2 684.05 | 50.14 | 309 | P31 |
| `runs / ema_450 / recent_double` | 1 863.32 | 53.20 | 311 | P31 |
| `runs / ema_450 / recent_delay` | 2 288.66 | 49.92 | 316 | P31 |
| `runs / risk4_0.015 / full` | 386 116.79 | 44.87 | 1 010 | P32 |
| `runs / risk4_0.015 / selection` | 90 165.89 | 44.87 | 678 | P32 |
| `runs / risk4_0.015 / recent` | 2 141.15 | 44.82 | 332 | P32 |
| `runs / risk4_0.015 / recent_double` | 1 472.80 | 49.62 | 336 | P32 |
| `runs / risk4_0.015 / recent_delay` | 1 929.19 | 45.38 | 337 | P32 |
| `runs / risk4_0.0175 / full` | 693 157.67 | 49.71 | 1 007 | P33 |
| `runs / risk4_0.0175 / selection` | 143 191.33 | 49.64 | 676 | P33 |
| `runs / risk4_0.0175 / recent` | 2 420.39 | 49.71 | 331 | P33 |
| `runs / risk4_0.0175 / recent_double` | 1 549.49 | 55.17 | 336 | P33 |
| `runs / risk4_0.0175 / recent_delay` | 2 122.13 | 50.27 | 337 | P33 |
| `runs / risk1_0.005 / full` | 589 064.27 | 53.39 | 1 010 | P34 |
| `runs / risk1_0.005 / selection` | 137 672.72 | 50.30 | 678 | P34 |
| `runs / risk1_0.005 / recent` | 2 139.36 | 53.39 | 332 | P34 |
| `runs / risk1_0.005 / recent_double` | 1 393.07 | 58.42 | 336 | P34 |
| `runs / risk1_0.005 / recent_delay` | 1 782.68 | 52.83 | 337 | P34 |
| `runs / risk1_0.0075 / full` | 828 112.94 | 53.88 | 1 007 | P35 |
| `runs / risk1_0.0075 / selection` | 172 709.22 | 52.19 | 676 | P35 |
| `runs / risk1_0.0075 / recent` | 2 397.42 | 53.88 | 331 | P35 |
| `runs / risk1_0.0075 / recent_double` | 1 495.59 | 59.26 | 336 | P35 |
| `runs / risk1_0.0075 / recent_delay` | 2 025.87 | 53.36 | 337 | P35 |
| `runs / risk1_0.0125 / full` | 1 609 983.97 | 56.78 | 992 | P36 |
| `runs / risk1_0.0125 / selection` | 289 249.28 | 56.78 | 668 | P36 |
| `runs / risk1_0.0125 / recent` | 2 783.04 | 55.30 | 324 | P36 |
| `runs / risk1_0.0125 / recent_double` | 1 591.88 | 60.35 | 330 | P36 |
| `runs / risk1_0.0125 / recent_delay` | 2 335.43 | 55.96 | 331 | P36 |
| `runs / exit15_volume175 / full` | 2 929 154.90 | 66.63 | 1 077 | P37 |
| `runs / exit15_volume175 / selection` | 789 021.51 | 51.83 | 724 | P37 |
| `runs / exit15_volume175 / recent` | 1 856.19 | 66.63 | 353 | P37 |
| `runs / exit15_volume175 / recent_double` | 1 113.49 | 73.23 | 359 | P37 |
| `runs / exit15_volume175 / recent_delay` | 1 849.20 | 66.95 | 358 | P37 |
| `runs / exit15_volume225 / full` | 1 166 984.85 | 54.34 | 838 | P38 |
| `runs / exit15_volume225 / selection` | 272 881.18 | 50.18 | 557 | P38 |
| `runs / exit15_volume225 / recent` | 2 138.27 | 54.34 | 281 | P38 |
| `runs / exit15_volume225 / recent_double` | 1 458.55 | 61.79 | 283 | P38 |
| `runs / exit15_volume225 / recent_delay` | 1 806.48 | 56.20 | 282 | P38 |
| `runs / exit15_ema400 / full` | 1 022 123.13 | 50.83 | 918 | P39 |
| `runs / exit15_ema400 / selection` | 196 551.58 | 50.65 | 621 | P39 |
| `runs / exit15_ema400 / recent` | 2 600.14 | 50.83 | 297 | P39 |
| `runs / exit15_ema400 / recent_double` | 1 841.33 | 52.87 | 298 | P39 |
| `runs / exit15_ema400 / recent_delay` | 2 431.14 | 50.68 | 305 | P39 |
| `runs / exit15_entry240 / full` | 1 455 101.07 | 53.84 | 915 | P40 |
| `runs / exit15_entry240 / selection` | 288 237.20 | 49.36 | 606 | P40 |
| `runs / exit15_entry240 / recent` | 2 524.14 | 53.84 | 309 | P40 |
| `runs / exit15_entry240 / recent_double` | 1 629.56 | 59.88 | 313 | P40 |
| `runs / exit15_entry240 / recent_delay` | 2 309.66 | 55.03 | 316 | P40 |
| `runs / exit15_risk175 / full` | 914 836.11 | 50.06 | 952 | P41 |
| `runs / exit15_risk175 / selection` | 189 628.77 | 47.40 | 630 | P41 |
| `runs / exit15_risk175 / recent` | 2 412.18 | 50.06 | 322 | P41 |
| `runs / exit15_risk175 / recent_double` | 1 596.22 | 55.22 | 326 | P41 |
| `runs / exit15_risk175 / recent_delay` | 2 294.39 | 50.64 | 328 | P41 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=12; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=14; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=16; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=18; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P8` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=20; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P9` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=20; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P10` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=30; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P11` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=50; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P12` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=60; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P13` : btc_ema=300; btc_exempt=false; channel1=160; channel4=10; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P14` : btc_ema=300; btc_exempt=false; channel1=160; channel4=15; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P15` : btc_ema=300; btc_exempt=false; channel1=160; channel4=25; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P16` : btc_ema=300; btc_exempt=false; channel1=160; channel4=30; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P17` : btc_ema=300; btc_exempt=false; channel1=160; channel4=40; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P18` : btc_ema=300; btc_exempt=false; channel1=80; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P19` : btc_ema=300; btc_exempt=false; channel1=120; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P20` : btc_ema=300; btc_exempt=false; channel1=200; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P21` : btc_ema=300; btc_exempt=false; channel1=240; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P22` : btc_ema=300; btc_exempt=false; channel1=280; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P23` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=1.5
- `P24` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=1.75
- `P25` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.25
- `P26` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.5
- `P27` : btc_ema=200; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P28` : btc_ema=250; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P29` : btc_ema=350; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P30` : btc_ema=400; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P31` : btc_ema=450; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P32` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.0075; risk4=0.015; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P33` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.00875; risk4=0.0175; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P34` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.005; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P35` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.0075; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P36` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.0125; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P37` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=1.75
- `P38` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.25
- `P39` : btc_ema=400; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P40` : btc_ema=300; btc_exempt=false; channel1=240; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P41` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.00875; risk4=0.0175; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0

### voisinage-15atr-controles-2026-12-16\02-results.json

Source locale sous `research\results` ; unité des capitaux : USDT.
Résultats enregistrés dans cet index : 85.

Repères de période : dataEnd : 2026-12-02T00:00:00+00:00 ; full : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; full_double : 1970-01-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_double : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00 ; recent_delay : 2024-11-01T00:00:00+00:00 à 2026-11-04T12:00:00+00:00.

| Chemin du résultat : variante et scénario | Capital | DD % | Trades | Paramètres |
|---|---:|---:|---:|---|
| `runs / reference_15 / full` | 1 134 814.10 | 54.13 | 1 003 | P1 |
| `runs / reference_15 / full_double` | 311 224.13 | 61.90 | 1 017 | P1 |
| `runs / reference_15 / recent` | 2 707.01 | 54.13 | 329 | P1 |
| `runs / reference_15 / recent_double` | 1 612.68 | 59.57 | 335 | P1 |
| `runs / reference_15 / recent_delay` | 2 303.99 | 54.68 | 336 | P1 |
| `runs / reference_2 / full` | 698 375.80 | 51.04 | 935 | P2 |
| `runs / reference_2 / full_double` | 337 234.82 | 55.34 | 935 | P2 |
| `runs / reference_2 / recent` | 2 374.00 | 48.79 | 305 | P2 |
| `runs / reference_2 / recent_double` | 1 796.72 | 51.29 | 305 | P2 |
| `runs / reference_2 / recent_delay` | 1 940.94 | 46.43 | 308 | P2 |
| `runs / exit4_14 / full` | 1 308 332.59 | 54.21 | 959 | P3 |
| `runs / exit4_14 / full_double` | 387 908.97 | 59.32 | 974 | P3 |
| `runs / exit4_14 / recent` | 1 976.45 | 54.21 | 323 | P3 |
| `runs / exit4_14 / recent_double` | 1 215.97 | 58.70 | 328 | P3 |
| `runs / exit4_14 / recent_delay` | 1 813.85 | 54.39 | 329 | P3 |
| `runs / exit4_15 / full` | 1 476 646.09 | 54.27 | 946 | P4 |
| `runs / exit4_15 / full_double` | 446 282.45 | 59.89 | 961 | P4 |
| `runs / exit4_15 / recent` | 2 626.05 | 54.27 | 319 | P4 |
| `runs / exit4_15 / recent_double` | 1 624.83 | 59.54 | 324 | P4 |
| `runs / exit4_15 / recent_delay` | 2 447.33 | 55.03 | 326 | P4 |
| `runs / exit4_16 / full` | 2 097 972.27 | 55.83 | 933 | P5 |
| `runs / exit4_16 / full_double` | 564 432.29 | 61.61 | 952 | P5 |
| `runs / exit4_16 / recent` | 2 748.72 | 55.83 | 313 | P5 |
| `runs / exit4_16 / recent_double` | 1 537.62 | 61.61 | 322 | P5 |
| `runs / exit4_16 / recent_delay` | 2 297.50 | 55.65 | 325 | P5 |
| `runs / exit4_17 / full` | 1 412 561.57 | 57.60 | 928 | P6 |
| `runs / exit4_17 / full_double` | 392 945.25 | 64.82 | 947 | P6 |
| `runs / exit4_17 / recent` | 2 525.75 | 57.60 | 310 | P6 |
| `runs / exit4_17 / recent_double` | 1 424.66 | 64.82 | 319 | P6 |
| `runs / exit4_17 / recent_delay` | 2 114.45 | 57.35 | 323 | P6 |
| `runs / exit4_18 / full` | 1 302 503.79 | 57.01 | 926 | P7 |
| `runs / exit4_18 / full_double` | 361 585.04 | 64.82 | 945 | P7 |
| `runs / exit4_18 / recent` | 2 344.40 | 56.96 | 309 | P7 |
| `runs / exit4_18 / recent_double` | 1 316.69 | 64.82 | 318 | P7 |
| `runs / exit4_18 / recent_delay` | 2 001.57 | 56.48 | 321 | P7 |
| `runs / entry1_80 / full` | 1 411 513.34 | 55.53 | 1 058 | P8 |
| `runs / entry1_80 / full_double` | 355 212.12 | 64.06 | 1 074 | P8 |
| `runs / entry1_80 / recent` | 2 501.45 | 55.45 | 348 | P8 |
| `runs / entry1_80 / recent_double` | 1 455.87 | 61.19 | 354 | P8 |
| `runs / entry1_80 / recent_delay` | 2 271.06 | 54.32 | 351 | P8 |
| `runs / entry1_100 / full` | 1 206 299.32 | 55.45 | 1 045 | P9 |
| `runs / entry1_100 / full_double` | 315 288.82 | 63.30 | 1 060 | P9 |
| `runs / entry1_100 / recent` | 2 617.16 | 55.45 | 344 | P9 |
| `runs / entry1_100 / recent_double` | 1 531.50 | 61.19 | 350 | P9 |
| `runs / entry1_100 / recent_delay` | 2 350.78 | 54.32 | 348 | P9 |
| `runs / entry1_120 / full` | 1 331 314.73 | 54.30 | 1 024 | P10 |
| `runs / entry1_120 / full_double` | 357 647.86 | 62.41 | 1 038 | P10 |
| `runs / entry1_120 / recent` | 2 838.02 | 54.13 | 336 | P10 |
| `runs / entry1_120 / recent_double` | 1 673.82 | 59.26 | 342 | P10 |
| `runs / entry1_120 / recent_delay` | 2 526.79 | 54.32 | 341 | P10 |
| `runs / entry1_140 / full` | 1 288 804.72 | 54.42 | 1 017 | P11 |
| `runs / entry1_140 / full_double` | 348 423.25 | 62.41 | 1 031 | P11 |
| `runs / entry1_140 / recent` | 2 752.67 | 54.42 | 334 | P11 |
| `runs / entry1_140 / recent_double` | 1 627.99 | 60.10 | 340 | P11 |
| `runs / entry1_140 / recent_delay` | 2 442.24 | 54.32 | 339 | P11 |
| `runs / entry1_160 / full` | 1 134 814.10 | 54.13 | 1 003 | P1 |
| `runs / entry1_160 / full_double` | 311 224.13 | 61.90 | 1 017 | P1 |
| `runs / entry1_160 / recent` | 2 707.01 | 54.13 | 329 | P1 |
| `runs / entry1_160 / recent_double` | 1 612.68 | 59.57 | 335 | P1 |
| `runs / entry1_160 / recent_delay` | 2 303.99 | 54.68 | 336 | P1 |
| `runs / entry1_240 / full` | 1 167 335.17 | 54.13 | 970 | P12 |
| `runs / entry1_240 / full_double` | 329 878.63 | 60.01 | 982 | P12 |
| `runs / entry1_240 / recent` | 2 639.34 | 54.13 | 319 | P12 |
| `runs / entry1_240 / recent_double` | 1 638.80 | 58.51 | 324 | P12 |
| `runs / entry1_240 / recent_delay` | 2 271.25 | 54.68 | 325 | P12 |
| `runs / entry1_260 / full` | 1 232 775.20 | 54.13 | 964 | P13 |
| `runs / entry1_260 / full_double` | 350 448.45 | 60.01 | 976 | P13 |
| `runs / entry1_260 / recent` | 2 726.03 | 54.13 | 316 | P13 |
| `runs / entry1_260 / recent_double` | 1 697.61 | 57.95 | 321 | P13 |
| `runs / entry1_260 / recent_delay` | 2 370.95 | 54.68 | 321 | P13 |
| `runs / entry1_280 / full` | 1 295 846.46 | 54.13 | 954 | P14 |
| `runs / entry1_280 / full_double` | 368 276.86 | 60.30 | 967 | P14 |
| `runs / entry1_280 / recent` | 2 736.52 | 54.13 | 314 | P14 |
| `runs / entry1_280 / recent_double` | 1 692.07 | 57.25 | 320 | P14 |
| `runs / entry1_280 / recent_delay` | 2 380.50 | 54.68 | 319 | P14 |
| `runs / entry1_300 / full` | 1 339 651.06 | 53.58 | 950 | P15 |
| `runs / entry1_300 / full_double` | 382 424.47 | 60.30 | 963 | P15 |
| `runs / entry1_300 / recent` | 2 742.61 | 53.58 | 313 | P15 |
| `runs / entry1_300 / recent_double` | 1 699.32 | 56.66 | 319 | P15 |
| `runs / entry1_300 / recent_delay` | 2 435.41 | 54.13 | 317 | P15 |
| `runs / entry1_320 / full` | 1 317 146.38 | 53.58 | 945 | P16 |
| `runs / entry1_320 / full_double` | 377 831.10 | 61.80 | 958 | P16 |
| `runs / entry1_320 / recent` | 2 776.39 | 53.58 | 312 | P16 |
| `runs / entry1_320 / recent_double` | 1 723.79 | 56.66 | 318 | P16 |
| `runs / entry1_320 / recent_delay` | 2 465.26 | 54.13 | 316 | P16 |

**Paramètres retrouvés dans le protocole ou les résultats**

- `P1` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P2` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=2.0; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P3` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=14; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P4` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=15; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P5` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=16; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P6` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=17; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P7` : btc_ema=300; btc_exempt=false; channel1=160; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=18; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P8` : btc_ema=300; btc_exempt=false; channel1=80; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P9` : btc_ema=300; btc_exempt=false; channel1=100; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P10` : btc_ema=300; btc_exempt=false; channel1=120; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P11` : btc_ema=300; btc_exempt=false; channel1=140; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P12` : btc_ema=300; btc_exempt=false; channel1=240; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P13` : btc_ema=300; btc_exempt=false; channel1=260; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P14` : btc_ema=300; btc_exempt=false; channel1=280; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P15` : btc_ema=300; btc_exempt=false; channel1=300; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0
- `P16` : btc_ema=300; btc_exempt=false; channel1=320; channel4=20; channel_d=20; delay_hours=0; entry_mode="breakout"; exit_scope="both"; fee=0.0005; h1_gate="accepted4h"; h1_parent=4; h1_weight=0.5; lock_floor=0.0; lock_trigger=0.0; long_only=false; max_leverage=5.0; max_same=99; max_slots=3; momentum_bars=168; overflow_budget=0.0; overflow_risk4=0.0; own_filter=false; partial_fraction=0.5; partial_r=0.0; portfolio_arm=0.0; portfolio_giveback=0.05; portfolio_target=0.0; ranking="default"; risk1=0.01; risk4=0.02; risk_d=0.0; risk_rule="fixed"; same_scope="both"; short_scale=1.0; side_budget=0.0; slip=0.00025; stagnation_bars=0; stagnation_r=0.5; stop_atr=1.5; tighten_r=0.0; tp_r=0.0; trail1=40; trail4=10; trail_d=10; vol_cap=1.0; vol_target=0.6; volume=2.0


## Test futur — sensibilité du filtre de tendance BTC (EMA 150/175/200)

**Statut : À TESTER — en attente du branchement du moteur de backtest. Aucun résultat n'est disponible.**

### Question
Le filtre de tendance BTC en EMA200 bloque-t-il trop de cassures haussières d'altcoins ? Une EMA plus courte pourrait autoriser des entrées plus tôt, mais aussi augmenter les faux signaux et le drawdown.

### Protocole
- Comparer **EMA150, EMA175 et EMA200 (référence actuelle)** pour le filtre BTC.
- Isoler le filtre : conserver strictement identiques les données, univers, signaux d'entrée/sortie, règles de volume, stops/cibles, risque, financement et coûts. Ne pas modifier d'autres paramètres dans cette campagne.
- Utiliser uniquement des valeurs connues à la clôture du timeframe concerné ; aucune fuite temporelle. Documenter précisément le calcul de l'EMA et le timeframe BTC.
- Enregistrer tous les signaux, y compris ceux bloqués par chaque variante, pour mesurer les opportunités refusées et les pertes évitées. Évaluer les signaux rejetés de manière contrefactuelle avec des hypothèses d'exécution réalistes, sans les compter automatiquement comme des trades exécutables.
- Mesurer au minimum : nombre de trades et de signaux supplémentaires, taux de trades gagnants (avec intervalle d'incertitude si possible), espérance nette, profit factor, rendement net, drawdown maximal, frais/slippage/funding, exposition et concentration par actif/régime BTC.
- Comparer sur les mêmes périodes chronologiques, avec validation hors échantillon / walk-forward ; vérifier la stabilité selon les régimes de marché et effectuer un stress de coûts doublés.
- Comparer également à la référence actuelle sans changement de paramètre. Définir les critères de décision avant les résultats ; ne pas choisir la période gagnante sur le seul échantillon d'entraînement.

### Critère de décision
Ne retenir une EMA plus courte que si elle améliore les résultats nets hors échantillon avec une robustesse acceptable, sans dégradation disproportionnée du drawdown et après coûts. **Le seul fait d'augmenter le nombre de trades ou de débloquer le signal XRP du 24/12 ne suffit pas.**

### Périmètre
Cette campagne concerne le filtre de tendance BTC du moteur concerné. Vérifier séparément les paramètres du moteur 4H et du moteur Trend Opti : ne pas supposer qu'ils utilisent la même EMA de référence. Aucun changement de stratégie active, aucune exécution réelle et aucun backtest avant le branchement du moteur.

## Traçabilité des alertes quotidiennes (ajout du 27/12/2026)

Les historiques détaillés sont maintenant séparés par marché :
- [Registre de recherche crypto](../research/knowledge/REGISTRE-CRYPTO.md)
- [Registre de recherche actions US](../research/knowledge/REGISTRE-ACTIONS-US.md)
- [Archive de l’alerte du 27 décembre 2026](../research/alerts/2026-12-27.md)

L’entrée EMA150/EMA175/EMA200 reste un **test futur documenté, non exécuté**. L’alerte du 27/12 l’a répétée à tort comme question du jour : elle ne doit plus être comptée comme une stratégie nouvelle. Toute alerte quotidienne doit être archivée, même lorsque la décision est « aucun candidat nouveau », « doublon » ou « preuves insuffisantes ». Les écritures automatiques sont limitées à la documentation de recherche et aux registres ; elles n’autorisent aucune modification du moteur, de la stratégie active, des secrets, ni aucun backtest.

## Index exhaustif des alertes quotidiennes — audit rétroactif du 27/12/2026

L'index [research/alerts/README.md](../research/alerts/README.md) répertorie les exécutions confirmées du 20 au 27 décembre 2026. Les archives manquantes du 20 au 26 ont été ajoutées et les deux registres complétés. Plusieurs anciennes sorties détaillées ne sont plus récupérables via l'historique consulté : ces dates sont marquées « archive partielle / contenu original non récupéré », pas réécrites comme des transcriptions. Aucune piste inconnue n'est supposée.

## Audit des cassures et métriques — 28 décembre 2026

Le [rapport d'audit des cassures prises/rejetées et correction des métriques](AUDIT-CASSURES-ET-METRIQUES-2026-12-28.md) conserve les chiffres du snapshot, l'analyse des filtres tendance/volume/financement, la correction des métriques de sorties par durée maximale et le protocole de comparaison des paramètres. Les stratégies actives et leurs paramètres n'ont pas été modifiés ; aucune nouvelle campagne de backtest n'a été exécutée.


## Analyse externe Polairyx — 28 décembre 2026

Le [rapport de recherche Polairyx](RECHERCHE-POLAIRYX-2026-12-28.md) identifie trois familles candidates à vérifier sans lancer de backtest : surprise macro + confirmation du prix/taux, extrêmes COT + confirmation de retournement, et filtre de régime macro pour les stratégies techniques existantes. Les deux registres marché contiennent désormais POL-01 comme candidat documenté mais non testé. Les règles proposées ne sont pas déclarées rentables ; il faut d'abord vérifier disponibilité des données historiques point-in-time et l'absence d'essai équivalent dans les résultats locaux non publiés. Aucun paramètre actif n'a été changé.


## Dossier IA — audit du code existant et pistes à valider (28/12/2026)

Le dossier [`research/ia/README.md`](../research/ia/README.md) documente les modules IA déjà présents, leur désactivation actuelle, l'estimation des coûts historiques, les cas d'usage proposés et le protocole d'évaluation. Décision : conserver `ai_analyst.py` et `ai_combo.py` comme référence, ne pas réactiver leur analyse généraliste par bougie ; tester d'abord un filtre contextuel étroit, déclenché par un candidat ou un événement, puis un modèle tabulaire numérique. Le modèle ne peut ni générer d'ordre ni contrôler le risque. Aucun paramètre de trading n'a été changé et aucun backtest IA nouveau n'a été exécuté.


## Index des registres dédiés et archives quotidiennes

Pour éviter de faire de cette synthèse un historique détaillé unique, utiliser les deux registres séparés et les archives datées :

- [Registre crypto](../research/knowledge/REGISTRE-CRYPTO.md) — statuts, doublons, propositions et résultats crypto.
- [Registre actions US](../research/knowledge/REGISTRE-ACTIONS-US.md) — statuts, doublons, spécifications et résultats actions.
- [Archive de recherche du 28 décembre 2026](../research/alerts/2026-12-28.md) — approfondissement documentaire de POL-01 sur les deux marchés ; aucune candidate nouvelle, aucun backtest.

Les archives sont chronologiques et ne remplacent pas les résultats historiques. L'absence d'un répertoire de résultats dans le dépôt accessible signifie « non vérifiable ici », pas « jamais testé ». Les résultats des stratégies crypto ne doivent pas être comparés directement aux résultats actions sans benchmarks, devises, risques et coûts propres à chaque marché.


## État de l'art IA et nouvelle candidate CARM — 28 décembre 2026

La revue [recherche/ia/05-ETAT-DE-LART-MARCHE.md](../research/ia/05-ETAT-DE-LART-MARCHE.md) compare les pratiques de marché, des études récentes sur la recherche factorielle avec LLM, l'écriture de règles fixes et les risques de divergence silencieuse du code généré. La candidate prioritaire documentée est [CARM — Context-Aware Risk Meta-labeler](../research/ia/06-STRATEGIE-CARM.md) : garder les signaux et sorties de la stratégie primaire, apprendre hors ligne à sélectionner les candidats selon leur résultat net attendu, et réserver le LLM à l'extraction d'événements non structurés ou à la génération de facteurs hors ligne dans un DSL limité. L'évaluation est strictement baseline vs modèle numérique vs modèle + variables d'événement ; l'IA reste désactivée et en shadow jusqu'à validation hors échantillon.

Cette recommandation est architecturale, pas une affirmation de rendement attendu. Aucun nouveau backtest n'a été exécuté, aucun paramètre actif n'a été changé. Le dossier [research/ia/README.md](../research/ia/README.md) constitue le point d'entrée de toute recherche IA ultérieure.


## Index de recherche — 29 décembre 2026

- [Archive de recherche du 29 décembre 2026](../research/alerts/2026-12-29.md) — approfondissement de POL-01 crypto ; piste actions US de continuation à créneau intraday répétitif classée NEEDS_MORE_EVIDENCE. Aucun candidat inédit prêt à tester ; aucun backtest.
- [Registre crypto](../research/knowledge/REGISTRE-CRYPTO.md) — ajout de l'alerte du 29/12.
- [Registre actions US](../research/knowledge/REGISTRE-ACTIONS-US.md) — ajout de `2026-12-29-US-01`, à dédoublonner et documenter davantage.

## Roadmap du pilote réel — janvier 2027

- [Roadmap vers le premier pilote réel, cible 29 janvier 2027](ROADMAP-PILOTE-REEL-2027-01.md) — gates G0 à G7, sélection entre 2 ATR et 1,5 ATR sur les résultats nets déjà disponibles, dimensionnement du pilote à 500 €, branchement du candidat choisi à Binance Demo, tests de cycle de vie, frais/funding, sécurité GitHub/CI/GCP et décision GO/NO-GO.
- Le miroir Binance Demo actuellement câblé sur le portefeuille 2 ATR est un banc d'essai d'exécution, pas un choix définitif de stratégie. Si 1,5 ATR offre la meilleure performance nette et passe les contraintes de risque, le connecteur doit être adapté et vérifié avant le pilote.
- État au 29/12/2026 : trois trades Demo ont été clôturés, tous perdants, avec zéro position ouverte et rapprochement réussi lors du dernier état vérifié. Échantillon insuffisant pour conclure sur la rentabilité. Le calcul du PnL par trade doit encore inclure le funding et le chemin Demo doit échouer de façon bloquante en cas d'erreur critique avant d'autoriser le réel.
- Aucun ordre réel n'est autorisé par cette roadmap. La date cible ne prime jamais sur les gates de sécurité.


## Index de recherche — 30 décembre 2026

- [Archive de recherche du 30 décembre 2026](../research/alerts/2026-12-30.md) — approfondissement de POL-01 crypto et de la réversion overnight actions via détecteur de saut; aucun candidat inédit prêt à tester.
- [Registre crypto](../research/knowledge/REGISTRE-CRYPTO.md) — ajout de l'alerte du 30/12; POL-01 reste NEEDS_MORE_EVIDENCE.
- [Registre actions US](../research/knowledge/REGISTRE-ACTIONS-US.md) — ajout de l'alerte du 30/12; la réversion après gap reste NEEDS_MORE_EVIDENCE.
- Priorité documentaire du jour : actions US, car l'étude primaire ouverte permet de formaliser une comparaison détecteur BNS vs seuil de gap, sans prétendre que la stratégie TR_opti est validée.
- Aucun backtest ni chiffre de performance TR_opti produit; aucun code, secret, runtime ou paramètre actif modifié.


## Index de recherche — 31 décembre 2026

- [Archive de recherche du 31 décembre 2026](../research/alerts/2026-12-31.md) — approfondissement sans candidat inédit : crypto POL-01 (surprise CPI vs prix seul) et actions US (réplication du détecteur BNS pour la réversion après gap).
- [Registre crypto](../research/knowledge/REGISTRE-CRYPTO.md) — entrée `ALERTE-2026-12-31-CRYPTO`; statut NEEDS_MORE_EVIDENCE, source scientifique consultée ne testant pas directement le signal CPI.
- [Registre actions US](../research/knowledge/REGISTRE-ACTIONS-US.md) — entrée `ALERTE-2026-12-31-US`; statut NEEDS_MORE_EVIDENCE, étude primaire BNS identifiée mais réplication exacte encore nécessaire.
- Priorité documentaire du jour : actions US, car l'article primaire accessible décrit un détecteur de saut et un protocole d'étude identifiables. Cela ne constitue pas une validation de la stratégie TR_opti.
- La veille Talos du 30/12/2026 est descriptive de la structure crypto récente, pas une preuve de rentabilité. Les deux README de résultats du 16/11 renvoient 404 aux chemins testés; l'historique correspondant reste partiellement inaccessible.
- Aucun backtest ni chiffre de performance TR_opti produit; aucun code, secret, runtime ou paramètre actif modifié.


## Univers sectoriel IA — actions US — 31 décembre 2026

- [Univers sectoriel de recherche actions US : IA et infrastructures](../research/knowledge/UNIVERS-ACTIONS-US-SECTORIEL.md) — univers V1 de fournisseurs d’accélérateurs, mémoire, fabrication, réseau/optique, alimentation/refroidissement, plus valeurs hyperscalers servant de sources de catalyseurs.
- La première étape est d’appliquer et comparer les spécifications existantes ORB et momentum relatif à cet univers, avec ablations des filtres sectoriels. Une hypothèse distincte à approfondir ensuite : transmission d’une surprise de capex hyperscaler aux fournisseurs.
- Statut : cadrage documentaire uniquement. Aucun backtest, résultat de performance, décision d’achat ou changement de stratégie active.


## Index des alertes quotidiennes — janvier 2027

- [Alerte de recherche du 1er janvier 2027](../research/alerts/2027-01-01.md) — crypto : approfondissement de la prévisibilité du funding comme coût de carry; actions US : ablation du filtre sectoriel sur ORB et momentum relatif. Aucun candidat inédit retenu, aucun backtest.
- Registres séparés : [crypto](../research/knowledge/REGISTRE-CRYPTO.md) · [actions US](../research/knowledge/REGISTRE-ACTIONS-US.md).
- Pas de changement sur le test EMA150/175/200 : protocole déjà documenté, en attente du moteur. La réversion après gap actions et la règle crypto de rendement retardé sur 24 h restent NEEDS_MORE_EVIDENCE.
