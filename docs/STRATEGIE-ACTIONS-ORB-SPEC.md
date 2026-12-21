# Spécification d’implémentation — stratégie actions ORB intraday (v1)

**Statut :** spécification à implémenter et à falsifier ; **non backtestée, non validée, non destinée à envoyer des ordres réels**.  
**Date :** 21 décembre 2026  
**Dépôt :** `cfr6fpxy8c-svg/TR_opti`  
**Objectif :** fournir à un assistant de codage une définition déterministe, testable et traçable d’une première stratégie actions, sans modifier le moteur crypto existant ni ses simulations Binance Demo.

---

## 0. Décision synthétique

- **Famille retenue pour le premier prototype :** cassure de range d’ouverture (*Opening Range Breakout*, ORB), avec filtre de marché, filtre de volume relatif, stop volatilité et clôture intraday.
- **Univers initial :** actions ordinaires américaines très liquides, cotées NYSE/Nasdaq ; positions longues uniquement en v1. Le moteur doit être conçu pour permettre ultérieurement un univers Euronext Paris, mais il ne faut pas mélanger les deux calendriers ou les deux modèles de coûts dans le premier test.
- **Unité de temps :** bougies de 5 minutes ; range calculé sur les 15 premières minutes de séance régulière américaine.
- **Courtier/API cible pour une éventuelle simulation connectée :** Interactive Brokers (IBKR), API TWS ou Web API, avec compte Paper Trading après activation. L’API ne constitue pas un fournisseur de données historiques gratuit garanti pour tous les besoins.
- **Mode initial obligatoire :** backtest local, puis simulation papier ; aucune transmission d’ordre réel. L’intégration API doit être isolée derrière une interface et désactivée par défaut.
- **Référence de performance :** pour les actions, comparer à la fois au buy-and-hold du benchmark de marché correspondant et à une stratégie intraday témoin sans filtre de marché. La référence crypto ATR 1.5 reste un benchmark crypto distinct : ne pas comparer naïvement les P&L en euros sans harmoniser devise, risque et périodes.
- **Décision actuelle :** c’est une hypothèse structurée, pas une promesse de rentabilité. Aucun résultat ne doit être publié comme validé avant exécution du protocole ci-dessous.

## 1. Hypothèse économique à falsifier

Les mouvements directionnels qui suivent l’ouverture peuvent persister lorsque :
1. le marché général n’est pas défavorable aux positions longues ;
2. une action liquide dépasse le range établi pendant les 15 premières minutes ;
3. la cassure est accompagnée d’un volume inhabituel ;
4. le mouvement est suffisamment ample pour couvrir commissions, spread, glissement et éventuels frais de données.

L’hypothèse n’est pas « les cassures marchent toujours ». Les fausses cassures, l’ouverture après annonce, les gaps et les coûts peuvent annuler tout avantage. L’objectif du filtre est de sélectionner des configurations ; sa valeur ajoutée doit être mesurée contre des témoins sans filtre.

## 2. Marché, calendrier et univers

### 2.1 Première version : actions américaines

- Marché : actions ordinaires US sur NYSE/Nasdaq, séance régulière uniquement.
- Fuseau de calcul de référence : `America/New_York` ; ne jamais coder en dur une conversion UTC fixe, car les changements d’heure américains et européens ne coïncident pas toujours.
- Séance régulière habituelle : 09:30–16:00 heure de New York, hors jours fériés, demi-séances et fermetures exceptionnelles. Le calendrier du marché est une dépendance explicite.
- Range d’ouverture : de 09:30 inclus à 09:45 exclu, calculé sur trois bougies de 5 minutes complètes.
- Fenêtre d’entrée : après 09:45 et jusqu’à 15:00 inclus, heure de New York. Pas de nouvelle entrée dans les 60 dernières minutes de séance.
- Toutes les positions sont fermées avant la fin de la séance ; aucune position overnight.
- Ne pas utiliser les données pre-market pour calculer les indicateurs de v1. Le gap pre-market peut être conservé comme variable descriptive, mais ne déclenche pas de trade dans la première version.
- Interdire ETF à levier, options, penny stocks, ADR illiquides, OTC, warrants, actions suspendues et titres sans données propres. Les ETF indiciels peuvent servir de filtre/benchmark, mais ne sont pas dans l’univers des actions candidates de v1.

### 2.2 Univers de départ, sans biais de survivance

Ne pas sélectionner les actions d’aujourd’hui puis les appliquer telles quelles à tout l’historique. C’est un biais de survivance.

Ordre de préférence :
1. univers historique daté incluant les titres radiés/acquis, si le fournisseur le permet ;
2. sinon, univers actuel limité à une période récente et clairement qualifié de test exploratoire biaisé, jamais preuve finale.

Univers point-in-time souhaité : constituants historiques du S&P 500 ou d’un univers large documenté, avec historique des changements. Ne pas prétendre avoir testé des titres radiés si les données ne les incluent pas.

Filtres de liquidité calculés uniquement avec les informations disponibles avant la séance :
- prix de clôture précédent ≥ 10 USD ;
- médiane du volume quotidien en dollars sur les 20 dernières séances ≥ 50 millions USD ;
- données 5 min complètes et valides pour la séance ;
- spread bid/ask observé avant l’entrée inférieur ou égal à 10 points de base du mid-price, si le fournisseur donne des quotes fiables. Si le spread n’est pas disponible, appliquer le scénario de coûts conservateur et marquer cette limite dans les résultats.
- limite de concentration : une seule position par émetteur ; ETF sectoriels exclus de l’univers candidat.

Le seuil de liquidité n’est pas une garantie d’exécution. En cas d’absence de données nécessaires, le titre est rejeté avec un motif explicite, pas accepté par défaut.

## 3. Définition des signaux (règles gelées de v1)

Les calculs sont réalisés sur bougies OHLCV de 5 minutes, horodatées par l’heure de clôture et alignées sur le calendrier de séance. Toutes les valeurs d’indicateurs utilisées pour décider à l’instant (t) doivent être calculées à partir de bougies entièrement clôturées avant (t).

### 3.1 Filtre de marché général

Utiliser SPY comme proxy du marché US :
- calculer l’EMA(20) et l’EMA(50) sur bougies de 5 minutes de séance régulière ;
- autoriser un signal long seulement si la dernière clôture complète de SPY est supérieure à VWAP de séance et si EMA20 ≥ EMA50 ;
- VWAP de séance est calculée depuis 09:30 New York, pondérée par le volume, à partir de bougies complètes ;
- si SPY ou ses données sont manquants/stales, ne pas trader.

Le filtre est intentionnellement simple et doit être comparé à un témoin sans ce filtre. Il ne faut pas utiliser la clôture future de la bougie en cours.

### 3.2 Range d’ouverture

Après la clôture complète de 09:45 New York :
- `OR_HIGH = max(high)` sur les trois bougies 09:30–09:45 ;
- `OR_LOW = min(low)` sur les mêmes bougies ;
- `OR_WIDTH = OR_HIGH - OR_LOW` ;
- calculer `ATR14` sur les bougies 5 minutes, méthode Wilder, à partir des bougies complètes. Pour la première entrée de la séance, utiliser l’ATR disponible à 09:45, sans utiliser de bougie future.
- rejeter la séance pour le titre si OR_WIDTH ≤ 0, si données manquantes, ou si `OR_WIDTH / close_09:45` est inférieur à 0,10 % ou supérieur à 2,0 %. Ces bornes sont des paramètres initiaux à vérifier, pas des constantes universelles.
- ne pas réinitialiser le range après une cassure ; un seul range par action et par séance.

### 3.3 Volume relatif

Pour une bougie de signal (t), calculer :
`RVOL = volume_t / median(volume_{t-20} ... volume_{t-1})`
- utiliser les 20 bougies 5 min complètes précédant la bougie de signal ; exclure la bougie courante du dénominateur ;
- si la médiane vaut zéro ou si l’historique est incomplet, rejeter ;
- condition de v1 : RVOL ≥ 1,5.

Amélioration ultérieure possible : comparer le volume à la même tranche horaire sur les 20 séances précédentes. Ne pas ajouter cette variante avant d’avoir évalué la version de base et figé son protocole.

### 3.4 Déclencheur long

Un signal candidat apparaît à la clôture d’une bougie 5 min après 09:45 et au plus tard à 15:00 New York si toutes les conditions sont vraies :
1. clôture de la bougie > OR_HIGH ;
2. clôture précédente ≤ OR_HIGH (évite de compter chaque bougie au-dessus du range comme une nouvelle cassure) ;
3. RVOL ≥ 1,5 ;
4. filtre SPY positif ;
5. critères de liquidité et de données valides ;
6. aucune position ou entrée en attente sur ce titre ;
7. moins de deux entrées déjà réalisées dans le portefeuille pour cette séance ;
8. perte journalière réalisée + latente du portefeuille supérieure à -1,0 % du capital au début de séance.

Le signal devient disponible seulement après clôture de la bougie. L’entrée simulée a lieu à l’ouverture de la bougie 5 min suivante, avec glissement défavorable et coût d’exécution. Si la prochaine bougie n’existe pas, est manquante ou survient après l’heure limite, annuler le signal.

**Pas de shorts en v1.** Les shorts nécessitent un modèle supplémentaire de disponibilité à l’emprunt, coût d’emprunt, restrictions de vente à découvert et règles propres au broker. Ne pas les simuler comme s’ils étaient toujours disponibles.

### 3.5 Garde-fou de poursuite de prix

Au moment de l’entrée simulée :
- `entry_reference = open_next_bar` ;
- si le prix d’ouverture est supérieur à `OR_HIGH + 0,5 * ATR14`, annuler le trade : la cassure est considérée comme trop étendue ;
- sinon accepter l’entrée au prix d’ouverture ajusté des coûts et du slippage.
Le filtre s’applique au prix exécutable simulé avant le coût, mais la définition exacte doit rester constante dans tous les tests.

## 4. Stop, taille et sorties

### 4.1 Stop initial

À l’entrée :
- `stop_distance = max(1.0 * ATR14, 0.5 * OR_WIDTH)` ;
- `stop_price = entry_price - stop_distance` pour une position longue ;
- rejeter le trade si `stop_distance / entry_price > 2.0%` ;
- arrondir les prix au tick valide du titre, dans le sens défavorable pour la simulation.

Le stop est une instruction de simulation. Il ne garantit pas une sortie à ce prix en cas de gap ou de forte volatilité.

### 4.2 Taille de position

- Risque cible par trade : 0,25 % du capital au début de séance.
- Budget de risque total sur positions simultanées : 0,50 % du capital de début de séance.
- Plafond de valeur notionnelle d’une position : 20 % du capital ; exposition brute totale : 50 % du capital.
- Au maximum deux entrées par séance pour tout le portefeuille.
- Ne pas réinvestir les gains intraday pour accroître le risque du jour : le capital de référence du risque est figé au début de séance.
- Pas de marge, pas d’emprunt, pas de levier en v1.
- Quantité initiale :
  `qty = floor(min(risk_budget / stop_distance, max_position_notional / entry_price))`
  puis réduire encore si les plafonds portefeuille sont dépassés.
- Si qty < 1 action, ignorer le signal.
- Arrondir les quantités à des actions entières dans la simulation de base. Les actions fractionnaires sont une extension de broker et ne doivent pas être supposées disponibles.

Le risque réalisé peut dépasser le risque théorique à cause des gaps, de l’exécution et des frais. Mesurer l’écart entre risque prévu et résultat réel.

### 4.3 Sorties

À chaque bougie 5 min complète après l’entrée, appliquer l’ordre logique suivant :
1. **Stop :** si le low touche le stop, sortie au stop ou au prix d’ouverture si la bougie ouvre sous le stop ; retenir le prix le plus défavorable disponible selon le modèle de gap.
2. **Objectif :** objectif fixe à +2R du prix d’entrée. Si le high touche l’objectif et que le stop n’a pas été touché dans la même bougie, sortir à l’objectif, en intégrant les coûts.
3. **Sortie de fin de séance :** clôturer au dernier prix exécutable disponible avant 15:55 New York, même si ni stop ni objectif n’ont été atteints.
4. **Données manquantes/suspension :** ne pas inventer un prix de sortie. Marquer la position comme non valorisable, interrompre l’agrégation des métriques et produire un incident de données.

Si le stop et l’objectif sont tous deux touchés dans une même bougie 5 min et que leur ordre est inconnu, utiliser une donnée plus fine si elle est disponible. Sinon, retenir le stop en premier (hypothèse défavorable) et compter l’événement ambigu. Ne jamais supposer l’objectif en premier par défaut.

Pas de trailing stop, prise partielle, renfort ou réentrée sur le même titre dans la v1. Ces règles peuvent être étudiées ultérieurement comme variantes séparées, pas intégrées discrètement.

## 5. Coûts, exécution et qualité des données

### 5.1 Coûts minimaux obligatoires

Le moteur doit permettre des coûts configurables par marché, broker et date :
- commissions d’achat et de vente, minimum par ordre et autres frais applicables ;
- spread bid/ask, si disponible ;
- slippage par côté ;
- frais réglementaires et de place applicables à la vente, si applicables ;
- conversion de devise USD/EUR si le compte de référence est en EUR ;
- taxes et fiscalité personnelle : rapportées séparément, pas intégrées sans hypothèses explicites ;
- coût des données de marché, rapporté comme coût opérationnel séparé, pas caché dans le P&L du trade.

Faute de devis réel fiable au moment de l’implémentation, utiliser les hypothèses initiales suivantes **comme scénarios d’étude, non comme tarifs garantis** :
- frais de commission : minimum 0,005 USD/action, minimum 1 USD par ordre ;
- slippage : 5 points de base par côté ;
- spread : demi-spread de 2 points de base par côté si aucun bid/ask historique n’est disponible ;
- scénario de stress : doubler commission variable, slippage et spread estimé.
Ces valeurs doivent être configurables et remplacées par un barème vérifié pour le compte, la place et la date avant de qualifier un résultat de robuste. Le modèle ne doit jamais compter deux fois le spread si un prix d’exécution basé sur bid/ask l’intègre déjà.

### 5.2 Modèle d’exécution

- Les signaux se produisent à la clôture d’une bougie ; ils ne peuvent pas être exécutés rétroactivement à ce close.
- Entrée à l’ouverture de la bougie suivante, plus glissement défavorable et frais.
- Pour un stop traversé par un gap, sortie au premier prix disponible défavorable, pas au niveau de stop garanti.
- Aucun ordre marché fictivement exécuté au prix médian.
- Le modèle doit distinguer prix signal, prix d’ordre théorique, prix exécuté simulé et coût total.
- Slippage peut être une fonction de spread, prix, volume et taille de l’ordre ; la v1 peut utiliser une règle fixe documentée mais doit signaler que l’impact de marché n’est pas modélisé.
- Les limites de prix et les arrondis au tick doivent être cohérents avec le marché.

### 5.3 Données

Champs minimum par barre : `symbol`, `timestamp_utc`, `open`, `high`, `low`, `close`, `volume`, `currency`, `venue`, `session`, source et version du jeu de données.
- Horodatage UTC stocké ; calendrier local utilisé pour calculs de séance.
- Détecter doublons, ordre temporel incorrect, bougies manquantes, OHLC incohérents, volume négatif, prix non positifs, barres de séance irrégulières et bougies incomplètes.
- Ajustements des splits et dividendes : utiliser les prix ajustés pour les indicateurs à long terme seulement si la source garantit des ajustements corrects ; exécutions simulées doivent préserver la cohérence des prix et des événements corporatifs. Documenter la convention.
- Aucun look-ahead : pas de données de clôture future, pas de liste de constituants actuels appliquée silencieusement au passé, pas de corrections ou ajustements connus seulement après la date testée.
- Si le fournisseur n’a pas de données historiques suffisantes, marquer la période comme indisponible plutôt que de compléter avec une source non vérifiée.

## 6. Plateforme envisagée pour la France

### 6.1 Choix technique : Interactive Brokers (IBKR), sans ordre réel

IBKR est le candidat privilégié pour un futur adaptateur broker car son API documentée prend en charge les actions internationales, les données de marché et les applications algorithmiques. Le dépôt doit néanmoins rester indépendant du broker : les backtests et le moteur de signaux ne doivent pas dépendre d’une connexion IBKR.

Documentation officielle :
- API et marchés couverts : https://www.interactivebrokers.com/en/trading/ib-api.php
- Tarification actions France : https://www.interactivebrokers.com/en/pricing/commissions-stocks.php
- API en paper account : https://www.interactivebrokers.com/support/faq/content/use-ibkrs-apis-paper-account-629299048
- Paper Trading : https://www.interactivebrokers.com/en/software/paperTrader2.php

Points à respecter :
- La disponibilité du compte, des produits, des marchés et des données dépend des permissions, de la résidence, de l’entité contractante et des abonnements de données.
- La documentation IBKR indique que le compte Paper Trading est accessible après approbation et financement du compte de production. Donc le backtest local doit être réalisable sans compte IBKR ; la simulation connectée est une étape distincte, non un prérequis.
- La simulation IBKR ne reproduit pas parfaitement les exécutions réelles (par exemple profondeur du carnet, certains types d’ordres et slippage). Conserver le backtest indépendant et documenter les écarts.
- Les API peuvent être gratuites pour certains comptes admissibles, mais les données de marché et les commissions ne sont pas nécessairement gratuites.
- Les tarifs sont susceptibles de changer ; ne jamais hardcoder un tarif trouvé dans la documentation en tant que vérité permanente.

### 6.2 Vérification réglementaire française

Avant d’ouvrir un compte ou d’utiliser un intermédiaire, vérifier **l’entité juridique contractante exacte** sur le registre REGAFI et les informations officielles AMF, et confirmer que les services envisagés sont autorisés pour un résident français. Une marque ou une page commerciale ne suffit pas. Sources AMF :
- https://www.amf-france.org/fr/espace-epargnants/savoir-bien-investir/choisir-un-professionnel/investir-aupres-dun-courtier-etranger
- https://www.regafi.fr/

Ce document ne constitue pas une confirmation juridique individualisée et ne garantit pas que chaque produit, marché ou type de compte est disponible. Le choix de l’API de trading ne règle pas à lui seul les obligations fiscales françaises.

### 6.3 PEA ou compte-titres ordinaire

Le premier prototype cible des actions américaines en intraday et des signaux qui nécessitent une API. Il doit donc être conçu pour un compte-titres ordinaire (CTO) de simulation. Ne pas supposer que le PEA permet de trader tout le même univers : son univers d’actifs éligibles est limité et les règles d’utilisation sont différentes. Si un mode PEA est ajouté plus tard, il doit avoir son propre univers d’instruments éligibles, ses contraintes de courtier, ses coûts et sa validation fiscale ; ne pas le présenter comme équivalent au CTO.

## 7. Architecture logicielle demandée à l’assistant de codage

Ne pas réécrire le scanner crypto, ses fichiers JSON, sa configuration ni ses workflows existants. Ajouter un sous-système actions isolé. Respecter la pile actuelle du dépôt (Python 3.11/3.12, bibliothèque standard privilégiée pour le moteur existant) et les conventions de tests.

Arborescence cible indicative — adapter après inspection du dépôt réel et éviter les doublons :
```
equities/
  __init__.py
  config.py             # configuration et validation stricte
  calendar.py           # sessions, jours fériés, demi-séances, fuseaux
  data.py               # protocole de données + validation
  indicators.py         # ATR, EMA, VWAP, médiane volume
  universe.py           # univers historique/liquidité, exclusions
  strategy_orb.py       # signaux déterministes, aucune I/O broker
  risk.py               # taille, plafonds, limites journalières
  execution.py          # simulateur de fill, gaps, spread, slippage, frais
  backtest.py           # moteur chronologique événementiel
  metrics.py            # statistiques, coûts, benchmarks, IC
  report.py             # rapport JSON/Markdown reproductible
  broker/
    __init__.py
    base.py             # interface broker paper/live (abstraction seulement)
    ibkr_paper.py       # futur adaptateur paper, jamais activé par défaut
tests/
  test_equities_*.py
config/
  equities_orb.json
research/
  results/equities/
  proposals/strategie-actions-orb-intraday.md
```

L’assistant doit d’abord inspecter l’arborescence existante et adapter cette proposition plutôt que créer aveuglément une seconde architecture. Les chemins ci-dessus sont indicatifs.

### 7.1 Interfaces recommandées

- `MarketDataProvider`: renvoie des barres historiques validées et les métadonnées de source.
- `TradingCalendar`: fournit sessions et horaires effectifs par marché/date.
- `Strategy`: fonction pure qui transforme les barres déjà clôturées et l’état courant en signal ou motif de rejet.
- `PortfolioRiskManager`: taille, exposition, limite journalière, nombre de trades et contraintes.
- `ExecutionModel`: prix de fill simulé, commissions, spread, slippage, gaps et ticks.
- `BacktestEngine`: avance strictement chronologiquement, gère cash, positions, ordres simulés, événements et valorisation.
- `BrokerAdapter`: interface séparée, avec mode explicite `paper` ou `live`; l’implémentation live doit rester absente ou inaccessible en v1.

Chaque signal et chaque rejet doit inclure un `reason_code` stable et des valeurs de calcul, pour permettre l’audit. Le moteur ne doit pas effectuer d’appels réseau pendant un backtest historique sauf téléchargement explicite préalable et journalisé.

### 7.2 Configuration

Tous les paramètres de stratégie et de coûts doivent être dans un fichier versionné avec schéma/version :
- marchés, timezone et calendrier ;
- intervalle des barres et range d’ouverture ;
- seuils de prix, liquidité, spread, RVOL et extension ;
- règles de filtre SPY ;
- ATR, stop, objectif R, heures de sortie ;
- risque par trade, exposition, trades max, perte max journalière ;
- commissions, minimum d’ordre, spread, slippage, change ;
- dates train/validation/test, benchmarks et scénarios de stress.

Validation de config : valeurs hors limites, champs inconnus, unités ambiguës, seuils incohérents ou absence de devise de base doivent provoquer une erreur claire, pas un fallback silencieux. Le rapport enregistre le JSON de config exact et son SHA-256.

### 7.3 Sorties et traçabilité

Chaque run doit produire dans un nouveau dossier, sans écraser un résultat antérieur :
- configuration complète et hash ;
- identifiants, fournisseur, couverture, dates et hash/version des données ;
- commit Git, version Python et version du moteur ;
- trades individuels et événements d’exécution ;
- courbe d’equity et drawdown ;
- métriques brutes et nettes, frais détaillés, motifs de rejet ;
- résultats par année, symbole, mois, heure d’entrée et régime ;
- comparaison benchmark et témoins ;
- statut final `REJECTED`, `INCONCLUSIVE`, `RESEARCH_CANDIDATE` ou `PAPER_READY`.
Aucun run ne peut être étiqueté `VALIDATED` simplement parce que le capital final est élevé.

## 8. Protocole de validation quantitatif

Les seuils ci-dessous sont des **garde-fous de recherche proposés**, à implémenter avant de voir les résultats. Ils ne sont pas une garantie statistique et peuvent rendre la stratégie non retenable. Si le test échoue, conserver le résultat et expliquer l’échec ; ne pas optimiser jusqu’à obtenir un résultat positif.

### 8.1 Étape 0 — validation des données et du moteur

Requis avant toute interprétation :
- au moins 99,5 % des barres attendues présentes pour les séances retenues, ou exclusions expliquées et publiées ;
- aucune barre OHLC invalide ou dupliquée dans l’échantillon utilisé ;
- calendrier et DST vérifiés par tests unitaires ;
- frais et slippage appliqués sur chaque exécution, entrée et sortie ;
- stops/targets ambigus résolus selon la règle défavorable ;
- mêmes données et conventions pour la stratégie et les témoins ;
- test de non-régression sur un jeu de données synthétique avec trades dont le résultat est calculable à la main.
Échec de l’un de ces contrôles = `INCONCLUSIVE`, pas validation.

### 8.2 Découpage temporel

Pour un historique suffisant :
- période minimale souhaitée : 8 années de données 5 min, si disponible avec qualité acceptable et univers point-in-time ; à défaut, le rapport précise la période réellement couverte ;
- 60 % des dates pour développement, 20 % pour validation chronologique, 20 % final hors échantillon, dans cet ordre temporel ;
- ajouter une validation walk-forward : fenêtre d’apprentissage glissante ou croissante, suivie de trois mois entièrement hors échantillon ; publier chaque pli, pas seulement la moyenne ;
- garder les 20 % finaux hors échantillon verrouillés jusqu’à ce que règles et paramètres soient gelés ;
- si de nombreuses variantes sont essayées, journaliser le nombre d’essais et appliquer une correction ou au minimum une discussion explicite du risque de sélection multiple ;
- ne jamais déplacer la frontière temporelle après avoir vu le résultat sans marquer l’essai comme exploratoire.

### 8.3 Métriques obligatoires

Calculer et publier, brut et net de tous les coûts :
- capital final et rendement cumulé ;
- CAGR sur capital effectivement investi et calendrier explicite ;
- drawdown maximal sur equity valorisée au minimum à chaque barre ;
- Sharpe et Sortino annualisés avec convention annoncée ;
- profit factor, espérance nette en R, moyenne et médiane des trades ;
- taux de réussite avec intervalle de confiance de Wilson à 95 % ;
- nombre de trades, trades par jour, durée moyenne, exposition, turnover ;
- coût total en devise et en % du P&L brut ;
- plus grande perte, pire jour, pire semaine, séries de pertes ;
- stabilité annuelle, par symbole, par tranche horaire et par régime ;
- corrélation des résultats avec SPY et comparaison au buy-and-hold du benchmark ;
- scénarios de coût de base, coûts doublés, retard d’une bougie, et slippage défavorable accru ;
- concentration : part du P&L provenant des 5 meilleurs trades et des 5 meilleurs symboles ;
- métriques de survie/ruine sous Monte Carlo par blocs de journées, si l’échantillon permet cette analyse.

### 8.4 Seuils minimaux proposés pour poursuivre vers paper

La stratégie peut être classée `RESEARCH_CANDIDATE` uniquement si toutes les conditions sont satisfaites :
1. espérance nette strictement positive sur le test hors échantillon et sur la validation walk-forward agrégée ;
2. profit factor net ≥ 1,15 sur le hors échantillon ;
3. au moins 300 trades hors échantillon au total, répartis sur au moins 100 séances et 20 titres, si les données le permettent ; sinon déclarer la puissance statistique insuffisante ;
4. drawdown maximal net ≤ 15 % avec le risque de 0,25 % par trade et les plafonds de portefeuille ; tout dépassement impose une révision du risque ou un rejet ;
5. scénario coûts doublés encore non catastrophique : espérance nette non négative ou, à défaut, statut `INCONCLUSIVE` et aucune transition vers paper automatisé ;
6. au moins 60 % des fenêtres walk-forward avec espérance nette positive et pas un seul trimestre/année qui fournisse plus de 50 % du P&L total ;
7. la stratégie filtrée doit montrer une amélioration mesurable contre le témoin sans filtre SPY, ou réduire clairement le drawdown sans dégrader fortement l’espérance ;
8. résultat supérieur ou complémentaire au benchmark pertinent sur une base ajustée au risque. Une stratégie intraday peut être utile par sa faible exposition ou sa diversification même si elle ne bat pas le benchmark sur le rendement brut ; ce cas doit être démontré, pas supposé ;
9. aucun défaut de données, biais de survivance non maîtrisé, look-ahead ou hypothèse de fill irréaliste connue.

Ces seuils sont des filtres de décision, pas des seuils optimisés. Un résultat sous le seuil reste un résultat utile de recherche, mais ne justifie pas une mise en production.

### 8.5 Témoins et ablations obligatoires

Comparer sur les mêmes dates, mêmes symboles, mêmes risques et mêmes coûts :
- **T0 :** stratégie ORB complète v1 ;
- **T1 :** ORB sans filtre SPY ;
- **T2 :** ORB sans filtre RVOL ;
- **T3 :** cassure du range d’ouverture avec entrée mais sans filtre de poursuite de prix ;
- **B1 :** buy-and-hold SPY sur la même période, avec exposition et frais déclarés ;
- **B2 :** benchmark intraday passif approprié ou rendement cash sans trade.
Ne pas choisir le meilleur témoin après coup sans publier tous les résultats.

### 8.6 Sensibilité pré-définie, après le test principal

Seulement après l’exécution du protocole principal, lancer une petite grille préenregistrée :
- range : 10, 15, 30 minutes ;
- RVOL : 1,25 / 1,5 / 2,0 ;
- stop ATR : 0,75 / 1,0 / 1,25 ;
- cible : 1,5R / 2R / 2,5R ;
- risque par trade : évaluation séparée de 0,10 %, 0,25 %, 0,50 % ; ne pas sélectionner le plus élevé juste parce qu’il produit le plus grand P&L.
Le test final hors échantillon ne doit pas servir à choisir les paramètres. Publier toute la grille et le nombre total de variantes.

## 9. Plan d’implémentation par étapes

### Phase A — inspection et conception
1. Inspecter le dépôt, les conventions de tests, la configuration, les moteurs replay/backtest existants et la documentation actions déjà présente.
2. Rechercher la campagne `equity-intraday-2026-11-16` et ses résultats si les fichiers sont accessibles ; éviter de répéter une famille déjà testée sans expliquer précisément la différence.
3. Documenter ce qui est réellement disponible : ne pas prétendre que des résultats locaux privés ont été consultés si l’assistant n’y a pas accès.
4. Proposer un plan de fichiers adapté et confirmer qu’aucun workflow crypto ne sera changé.

### Phase B — moteur hors ligne sans broker
1. Ajouter configuration et validation.
2. Ajouter calendrier et normalisation des barres.
3. Ajouter indicateurs et signaux purs.
4. Ajouter modèle d’exécution et gestion de portefeuille.
5. Ajouter backtest causal et benchmarks.
6. Ajouter tests unitaires de règles, coûts, gaps, limites journalières, DST et absence de look-ahead.
7. Ajouter rapport reproductible et artefacts de résultats sous un chemin nouveau.
8. Exécuter uniquement les tests locaux disponibles. Si l’environnement d’exécution n’est pas disponible, le signaler ; ne pas prétendre que les tests passent.

### Phase C — recherche
1. Vérifier la qualité, la couverture et les droits d’usage des données.
2. Exécuter le protocole v1 sans tuning.
3. Publier les résultats et le verdict, même négatifs.
4. Seulement après le rapport principal, effectuer les témoins, stress tests et grille de sensibilité.
5. Ajouter le résumé dans `docs/SYNTHESE-RECHERCHE.md` sans effacer l’historique ni extrapoler à d’autres marchés.

### Phase D — simulation connectée IBKR (ultérieure, approbation distincte)
1. Vérifier le registre, l’entité contractante, les permissions et abonnements du compte.
2. Créer un adaptateur paper isolé, sans code live.
3. Exiger une variable d’environnement explicite `TRADING_MODE=paper` ; si absente ou différente, refuser de démarrer le composant broker.
4. Interdire toute API d’ordre réel, tout accès à un compte réel et toute lecture/écriture de secrets dans le code ou les artefacts.
5. Comparer les signaux, quotes, coûts et fills simulés pendant au moins 60 séances de marché, puis mesurer l’écart au backtest.
6. Aucune automatisation d’ordre réel, aucune modification de portefeuille et aucune activation live sans demande et validation explicites ultérieures.

## 10. Sécurité et limites de fonctionnement

- Mode par défaut : `backtest`; mode `paper` nécessite une configuration explicite.
- La version v1 ne doit contenir aucune route d’exécution réelle.
- Ne pas enregistrer credentials, tokens, identifiants de compte ou réponses sensibles dans GitHub, JSON publics, logs ou artefacts.
- Toute erreur de données, horloge, calendrier, broker ou état de compte doit mettre le système en échec fermé : pas de nouveau signal ni ordre simulé non fiable.
- Limites impératives : deux trades/jour, risque de 0,25 % par trade, risque ouvert total de 0,50 %, perte journalière maximale de 1,0 %, exposition brute ≤ 50 %, aucune position overnight.
- Le franchissement d’une limite arrête les nouvelles entrées pour la séance et déclenche un événement d’audit.
- Le système doit distinguer un signal théorique, une entrée simulée, un fill paper et un ordre réel ; aucun état ne doit être nommé « exécuté » s’il n’a été que simulé.

## 11. Critères d’acceptation technique

La livraison du coding assistant est acceptable uniquement si :
- [ ] le scanner crypto et les intégrations Binance Demo existantes restent inchangés ;
- [ ] le moteur actions peut s’exécuter sans credentials et sans connexion broker ;
- [ ] les règles ORB de ce document sont implémentées à l’identique et paramétrées ;
- [ ] le backtest est causal, déterministe, reproductible et n’utilise pas de barre incomplète ;
- [ ] les frais sont appliqués à chaque côté et détaillés ;
- [ ] les stops traversés par gap et les bougies ambiguës utilisent l’hypothèse défavorable ;
- [ ] l’univers, les données radiées, les splits/dividendes et les limites de données sont documentés ;
- [ ] les benchmarks et ablations sont exécutés sur les mêmes données ;
- [ ] les seuils de validation sont codés et un résultat peut être rejeté automatiquement ;
- [ ] tous les tests unitaires passent dans l’environnement effectivement utilisé, avec logs vérifiables ;
- [ ] le rapport inclut les résultats négatifs et le statut `INCONCLUSIVE` si les données sont insuffisantes ;
- [ ] l’adaptateur IBKR est séparé, paper-only et désactivé par défaut ;
- [ ] aucune commande ou clé ne peut envoyer un ordre réel en v1 ;
- [ ] les docs, la configuration, les tests et les résultats sont commités dans des chemins nouveaux sans écraser de résultats précédents.

## 12. Sources officielles à revalider au moment de l’intégration

- Interactive Brokers API : https://www.interactivebrokers.com/en/trading/ib-api.php
- IBKR API et Paper Trading : https://www.interactivebrokers.com/support/faq/content/use-ibkrs-apis-paper-account-629299048
- IBKR commissions actions : https://www.interactivebrokers.com/en/pricing/commissions-stocks.php
- IBKR PaperTrader et limites du simulateur : https://www.interactivebrokers.com/en/software/paperTrader2.php
- AMF — vérification d’un courtier étranger : https://www.amf-france.org/fr/espace-epargnants/savoir-bien-investir/choisir-un-professionnel/investir-aupres-dun-courtier-etranger
- REGAFI : https://www.regafi.fr/
- Calendrier officiel Euronext : https://www.euronext.com/en/trading/trading-hours-holidays

Les sources et tarifs doivent être reconsultés avant toute connexion réelle. Le présent document est une spécification de recherche et de développement, pas une recommandation d’achat, une validation de courtier individualisée ni une garantie de performance.
