# Cartographie de 10 fournisseurs de stratégies/robots de trading

**Date de veille :** 23 décembre 2026  
**Dépôt :** TR_opti  
**Statut :** recherche documentaire ; aucune stratégie de cette fiche n'a été backtestée par cette étude.  
**Objectif :** repérer des stratégies ou familles de stratégies vendues/publiquement présentées par dix fournisseurs, enlever les doublons conceptuels, puis décider lesquelles méritent une formalisation indépendante dans TR_opti.

> **Méthode et limite importante.** Les dix sources ci-dessous ont été retenues pour leur pertinence et la présence de descriptions publiques de robots, outils ou stratégies ; ce n'est pas un classement de rentabilité ni une affirmation qu'elles sont les dix meilleures du marché. Les affirmations sur les performances proviennent parfois des vendeurs eux-mêmes et ne sont pas traitées comme des preuves indépendantes. Pour les produits boîte noire, nous ne pouvons pas reconstruire leur logique exacte. Les règles proposées pour TR_opti doivent être conçues indépendamment à partir d'informations publiques, et non copiées depuis un logiciel ou un contenu privé.

## 1. Les dix sources retenues

### 1 — AlgoSphere
**Type :** accompagnement, robots et outils d'automatisation.  
**Ce qu'ils présentent publiquement :** robot ICT/SMC, Gold Scalper Trading EA dans une publication publique du fondateur, robots adaptés aux contraintes de prop firms, robots d'arbitrage HFT, outils Spherizer et génération/automatisation de stratégies.  
**Mécanismes exploitables pour la veille :** ICT/SMC, scalping de l'or, contrainte de perte prop firm, arbitrage HFT.  
**Transparence :** les pages consultées ne donnent pas le code ni les règles complètes de chaque robot. On ne doit donc pas présenter nos hypothèses comme une reproduction de leurs systèmes.  
**Sources :** [site officiel](https://algosphere.fr/), [services](https://algosphere.fr/nos-services), [CGV](https://algosphere.fr/cgv), [publication LinkedIn du fondateur — Gold Scalper Trading EA](https://fr.linkedin.com/in/antoine-bussiere-5a2814324).

### 2 — Quantified Strategies
**Type :** boutique de stratégies systématiques avec règles d'entrée/sortie et résultats de backtests publiés par le vendeur.  
**Exemples publiquement listés :** 200-Day Moving Average sur SPY ; stratégie overnight sur SPY/QQQ ; ADX + RSI sur QQQ ; Bollinger Bands + RSI sur SMH ; Breakout Swing sur GLD ; Gold Seasonal Trend ; Gold Weekly Mean Reversion ; Seasonal Strategy for Bitcoin ; Day-of-Week Effect ; Turn of the Month ; Long Momentum sur QQQ ; rotation sectorielle mensuelle.  
**Mécanismes intéressants :** calendrier/seasonality, détention overnight, rotation de secteurs, momentum de moyen terme, retours à la moyenne, breakout sur ETF.  
**Transparence :** le catalogue expose des noms et des descriptions, et certains produits donnent les règles et statistiques. Ces résultats demeurent ceux du vendeur et doivent être reconstruits indépendamment, avec les mêmes conventions puis des tests séparés.  
**Sources :** [site](https://www.quantifiedstrategies.com/), [boutique et liste de stratégies](https://quantifiedstrategies.myshopify.com/collections/all?view=three-pack).

### 3 — Trade Ideas / Holly AI
**Type :** génération de signaux actions US à partir d'une bibliothèque propriétaire de stratégies.  
**Exemples nommés documentés :**
- **The 5 Day Bounce** : titre proche du bas de son range sur cinq jours, déclenchement de dépassement de résistance et nouveau plus haut horaire ; logique de retournement/survente.
- **Alpha Predators** : titres momentum avec prix sous un seuil, pullback et confirmations multi-horizons.
- **Bon Shorty** : stratégie short répertoriée dans leur guide.
  
**Mécanismes intéressants :** rebond de survente, momentum après repli, filtres multi-timeframes et réentrée après stop.  
**Transparence :** le guide donne des descriptions générales, mais précise que les paramètres sont propriétaires/non personnalisables ; les signaux ne suffisent pas à reconstruire toutes les règles.  
**Sources :** [guide des stratégies Holly](https://www.trade-ideas.com/hollyguide/Holly_AI_Strategies.html), [fonctionnement des signaux Holly](https://www.trade-ideas.com/features/ai-signals/).

### 4 — MetaTrader Market (MQL5)
**Type :** place de marché regroupant de nombreux vendeurs de robots et d'indicateurs. Il s'agit d'une marketplace, pas d'un unique système.  
**Produits observés dans les listings publics :**
- **NYX Liquidity Reactor** : robot XAUUSD H1 mentionnant dealing range, liquidité, BOS/CHoCH, FVG et OTE.
- **Scraper Gold MT5** : EA XAUUSD décrit comme utilisant quatre moteurs de breakout.
- **The Gold Space** : breakout swing sur XAUUSD, ordres stop autour des swing highs/lows avec SL/TP.
- **TNG Gold Aldebaran** : plusieurs moteurs autour des niveaux de swing avec trailing stop, revendiqué sans grid/martingale.
- **Ghost Scalper MT5** : plusieurs moteurs de breakout/momentum sur l'or.

**Mécanismes intéressants :** balayage/liquidité SMC, breakout des swings, confirmation multi-timeframes, trailing stops. Plusieurs produits listés relèvent de la même famille : ils ne deviennent pas autant de nouvelles stratégies parce qu'ils ont un nom différent.  
**Transparence :** les descriptions publiques sont celles des vendeurs ; un code source complet, une validation indépendante et des exécutions réelles comparables ne sont pas établis par une page produit.  
**Source :** [market robots MT5](https://www.mql5.com/en/market/mt5/expert).

### 5 — LuxAlgo
**Type :** indicateurs, signaux et outils de visualisation/backtesting, plus que vente de robots complètement transparents.  
**Produits pertinents :**
- **Price Action Concepts** : swing structure, order blocks, fair value gaps, liquidity sweeps et niveaux de structure.
- **Signals & Overlays** : moteur trend-following adaptatif, signaux contrarians, sorties, Smart Trail/trailing stop, zones de retournement et classifieur adaptatif qui note certains signaux.

**Mécanismes intéressants :** SMC/price action, suivi de tendance adaptatif, signaux contrarians et filtrage/classification.  
**Transparence :** les familles d'indicateurs sont décrites, mais les règles exactes des modèles internes et leurs résultats indépendants ne sont pas complètement visibles dans la page produit. Le simple fait qu'un signal soit affiché par un indicateur ne constitue pas un avantage net de coûts.  
**Sources :** [Price Action Concepts](https://www.luxalgo.com/library/indicator/luxalgo-price-action-concepts/), [Signals & Overlays](https://www.luxalgo.com/library/indicator/luxalgo-signals-overlays/).

### 6 — Forex Fury
**Type :** robot Forex automatisé avec configurations réglables.  
**Mécanisme publiquement décrit :** fenêtre de trading basée sur l'heure (environ 16 h–17 h EST selon la page), filtres de range et de spread, réglages longs/shorts, risque configurable et filtre stochastique dans un exemple de configuration publique. La documentation précise qu'il ne s'agit pas d'une performance garantie ; les résultats varient selon le marché, les paramètres et l'exécution.  
**Mécanisme intéressant :** scalping/time-window autour d'une période ciblée, avec filtres de range et de spread.  
**Prudence :** un exemple de configuration ne prouve pas qu'il s'agit de la configuration de tous les utilisateurs ou de la logique optimale. Un réglage de type grid/stop large peut masquer un risque de queue.  
**Sources :** [approche de trading](https://www.forexfury.com/about-us/), [FAQ](https://www.forexfury.com/faq/).

### 7 — FXautomater
**Type :** robots Expert Advisors Forex vendus et parfois proposés gratuitement.  
**Produits observés :**
- **BF Scalper PRO** : M15, avec paramètres TP/SL, logique basée sur ATR, filtre actualités, filtre volatilité, protection spread/slippage et système de sortie du vendredi ; le grid est optionnel.
- **Trend Power Bot** : M5 sur GBPUSD, TP/SL, trailing stop et protection spread/slippage ; la fiche fait aussi état d'une option de martingale dans la gestion du risque.

**Mécanismes intéressants :** scalping sur timeframe court, ATR, filtres actualités/volatilité, sortie temporelle.  
**Prudence :** une longue performance de backtest annoncée par le vendeur n'est pas une validation hors échantillon indépendante. Les options grid/martingale doivent être testées comme variantes de risque, jamais activées par défaut.  
**Sources :** [BF Scalper PRO](https://www.fxautomater.com/forex-robots/bf-scalper-pro), [Trend Power Bot](https://www.fxautomater.com/free-forex-robots/trend-power-bot).

### 8 — Coinrule
**Type :** plateforme de construction/exécution de stratégies conditionnelles sur plusieurs exchanges, avec modèles prêts à personnaliser.  
**Familles annoncées :** trend-following, mean reversion, DCA/accumulation, breakout de volatilité et règles basées sur indicateurs (RSI, moyennes mobiles, niveaux de prix, volume et conditions temporelles).  
**Mécanismes intéressants :** moteur à règles configurables, signaux multi-indicateurs, conditions horaires, exécution multi-exchanges.  
**Transparence :** la plateforme donne des exemples de règles mais n'est pas un vendeur d'une unique stratégie éprouvée. Il faut prendre une combinaison déterminée et la figer pour en tester la valeur nette.  
**Sources :** [Trading bot](https://coinrule.com/trading-bot/), [stratégies crypto](https://coinrule.com/crypto-trading-strategies/).

### 9 — Bitsgap
**Type :** plateforme de bots crypto prédéfinis/configurables.  
**Bots/familles nommés publiquement :**
- **GRID** : ordres d'achat/vente étagés dans un range.
- **LOOP** : stratégie de range visant à conserver le profit au fil des oscillations.
- **DCA** : position initiale suivie d'ordres additionnels si le prix évolue contre la position, puis sortie sur objectif.
- **QFL** : achat après chute sous une base récente, dans l'espoir d'un rebond.
- **BTD (Buy the Dip)** : accumulation pendant les baisses.
- **DCA Futures / COMBO / GRID Futures** : variantes directionnelles sur contrats à terme, comportant le risque de levier/liquidation.

**Mécanismes intéressants :** grid de range, retours après chute rapide, moyennage/DCA et stratégie avec position directionnelle.  
**Prudence :** le moyennage peut accroître fortement l'exposition pendant une baisse persistante. Un bot qui ferme régulièrement des petits gains peut tout de même subir des pertes de queue importantes. Le levier rend ces risques plus aigus.  
**Sources :** [bots spot](https://bitsgap.com/crypto-trading-bot/spot-trading-bots), [carte des bots et régimes de marché](https://bitsgap.com/fr/academie/bots-de-trading/quel-bot-pour-quel-marche), [documentation DCA](https://bitsgap.com/helpdesk/article/18010612753436-What-is-DCA-Bot).

### 10 — Tickeron
**Type :** signaux et robots IA sur actions américaines et ETF.  
**Offre publique :** robots single-agent, double-agent et multi-agent, signaux intraday, moteurs de détection de patterns, prédiction de tendance et analyse par modèles propriétaire.  
**Mécanismes intéressants :** ranking d'actions, détection de configurations de prix, combinaison de signaux et sélection adaptée au régime de marché.  
**Transparence :** les descriptions publiques ne donnent pas les règles complètes ni les modèles des bots propriétaires. Nous pouvons reproduire des questions génériques de ranking/classification, pas prétendre connaître leurs modèles. Les annonces de backtests/forward tests restent celles de la plateforme et exigent une vérification de méthodologie.  
**Source :** [AI trading bots pour actions US/ETF](https://tickeron.com/bot-trading/).

## 2. Déduplication — catalogue de mécanismes uniques

Les dix fournisseurs affichent beaucoup de produits, mais une grande partie est constituée de variantes de quelques familles. Le tableau suivant regroupe les mécanismes équivalents, même s'ils portent des noms commerciaux différents.

| ID de veille | Famille unique | Fournisseurs / produits qui la suggèrent | Statut par rapport à TR_opti | Décision provisoire |
|---|---|---|---|---|
| V01 | ICT/SMC : sweep de liquidité → BOS/CHoCH → FVG/retest | AlgoSphere, MQL5 NYX Liquidity Reactor, LuxAlgo Price Action Concepts | Cassures et multi-timeframes déjà étudiées ; la séquence exacte n'est pas confirmée comme testée | **À dédupliquer précisément, puis priorité haute si distincte** |
| V02 | Breakout swing sur hauts/bas récents, ordre stop, SL/TP et trailing | MQL5 Gold Space / TNG Gold Aldebaran / Scraper Gold | Très proche des familles de cassure déjà explorées en crypto ; adaptation XAUUSD reste un marché distinct | Priorité basse à moyenne, uniquement si données XAUUSD/moteur disponibles |
| V03 | Scalping d'or ou Forex dans une plage horaire, filtré par range/spread/volatilité | AlgoSphere Gold Scalper (règles inconnues), Forex Fury, FXautomater BF Scalper PRO | Famille scalping/session ; certaines règles de coûts sont différentes, mais l'edge exact des produits est opaque | À formaliser indépendamment, sans prétendre copier les robots |
| V04 | Rebond après survente ou pullback de titre momentum | Trade Ideas 5 Day Bounce / Alpha Predators | Mean reversion et momentum existent déjà dans TR_opti ; la version actions US peut rester distincte selon les historiques actions | À vérifier dans les anciens résultats actions avant formalisation |
| V05 | Effets calendaires, overnight, jour de semaine, fin/début de mois, saisonnalité | Quantified Strategies | La synthèse résume des expérimentations multi-marchés mais ne suffit pas à confirmer toutes ces règles exactes | **Candidat important à vérifier** sur actions/ETF, avec contrôles multiples et univers point-in-time |
| V06 | Moving average long-terme / trend-following (ex. 200 jours SPY) | Quantified Strategies ; certains signaux LuxAlgo | Très proche du trend-following / EMA déjà étudié, mais les effets d'ETF actions peuvent avoir leurs spécificités | Ne pas appeler « nouvelle » ; étude actions distincte seulement si manque historique précis |
| V07 | Oscillateur / bandes de volatilité pour retour à la moyenne | Quantified Strategies Bollinger/RSI/ADX ; LuxAlgo contrarian | Le mean reversion a déjà été essayé en crypto ; équivalence exacte sur actions/ETF à vérifier | Ne pas prioriser sans hypothèse d'avantage propre au marché |
| V08 | Grid / moyenne à la baisse / DCA / Buy-the-Dip | Bitsgap GRID/DCA/QFL/BTD ; modèles Coinrule | Proche de mean-reversion et gestion d'exposition ; risque asymétrique et exposition croissante | Faible priorité ; n'envisager que si le risque de ruine et l'exposition maximale sont explicitement bornés |
| V09 | Signaux IA propriétaires / sélection dynamique d'algorithmes | Trade Ideas Holly, Tickeron | Pas directement comparable à une règle transparente ; filtres/ranking déjà explorés en partie | Les modèles privés ne sont pas reproductibles ; tester uniquement une baseline indépendante et interprétable |
| V10 | Filtre d'actualités et d'événements économiques | FXautomater news filter, hypothèse indépendante | La synthèse cite filtres de marché et volatilité, mais ne confirme pas une étude événementielle exacte | À vérifier ; exige calendrier horodaté et tests de spread/slippage pendant annonces |
| V11 | Contraintes de prop firm comme couche de risk management | AlgoSphere | Drawdown/risk-control déjà étudiés ; ce n'est pas un nouvel alpha | Étude opérationnelle sur une stratégie existante, après choix de règles publiques précises |
| V12 | Arbitrage HFT / microstructure | AlgoSphere | Les coûts/délais/liquidité ont été étudiés, mais pas nécessairement un carnet d'ordres HFT réaliste | Hors priorité tant que données Level 2, latence, files et simulation de fills sont absentes |
| V13 | Génération automatique et optimisation de stratégies | Outils IA/Optimizer présentés par AlgoSphere ; sélection adaptative chez LuxAlgo/Tickeron | La synthèse comporte déjà des optimisations de paramètres/voisinages, et les méthodes propriétaires ne sont pas connues | Ne pas rechercher à reproduire un logiciel ; identifier une lacune méthodologique précise uniquement |

**Attention à la nouveauté :** les concepts sont dédupliqués entre fournisseurs, mais leur historique exact dans TR_opti ne peut pas toujours être confirmé avec la synthèse seule. Les anciennes études actions/indices citées dans la synthèse doivent être inspectées lorsque leurs fichiers détaillés sont accessibles. À défaut, le statut reste « à vérifier », pas « jamais testé ».

## 3. Pistes les plus pertinentes à examiner pour une future campagne TR_opti

### Priorité A — Effets calendaires/overnight sur actions US et ETF (V05)
**Pourquoi :** les exemples publics incluent la détention overnight, la fin de mois, les jours de semaine et la saisonnalité. Ces effets sont plus distincts de la grosse famille de cassures crypto ; certaines règles sont suffisamment simples à spécifier indépendamment.  
**Première question testable :** un effet calendar/overnight annoncé persiste-t-il sur un univers historique point-in-time et hors échantillon, net de frais et en comparaison avec SPY/QQQ ?  
**À définir avant test :** une seule règle exacte (par exemple une période calendaire définie), univers et actifs, horodatage d'entrée/sortie, frais, benchmark, traitement des distributions, règles de sélection et corrections du risque de tests multiples. Ne pas tester tout le catalogue puis ne retenir que le meilleur sans correction.  
**Dédoublonnage :** vérifier les répertoires historiques « other markets » et « equity intraday » mentionnés dans SYNTHESE-RECHERCHE.md. Ne pas inférer que cet effet n'a jamais été testé sur la seule base de l'absence de détail.

### Priorité B — SMC mécanique sweep → réintégration → cassure de structure → retest (V01)
**Pourquoi :** c'est une famille de produits publiquement mise en avant par AlgoSphere, MQL5 et LuxAlgo. Une seule piste indépendante doit être créée pour ne pas tester trois fois la même idée sous trois marques.  
**Première question testable :** la séquence complète ajoute-t-elle une espérance nette aux cassures ordinaires, et quelle composante (sweep, structure, FVG) apporte réellement une information incrémentale ?  
**À définir :** actifs, session, swings causalement confirmés, précision du niveau de sweep, expiration de la FVG, ordre de fill, stop, sortie, taille et coûts.  
**Dédoublonnage :** comparer exactement la séquence aux résultats historiques de cassure, filtres de liquidité, multi-timeframe et retour à la moyenne. La différence ne doit pas se réduire à changer des seuils.

### Priorité C — Rebond après survente / pullback momentum sur actions US (V04)
**Pourquoi :** Trade Ideas documente des stratégies de rebond et de pullback sur des titres sélectionnés en intraday. Cela peut apporter une question distincte des deux spécifications actions déjà présentes (ORB et momentum relatif), si l'historique ne couvre pas déjà la même logique.  
**Première question testable :** un filtre de survente sur cinq jours combiné à un déclencheur intraday défini améliore-t-il les entrées par rapport à une simple règle de cassure ou de momentum relatif ?  
**À définir :** univers point-in-time, seuil de prix/liquidité, mesure de range cinq jours, signal de déclenchement, stop, sortie intraday, coût et benchmark.  
**Dédoublonnage :** inspecter en priorité les résultats historiques actions/indices, puisque la synthèse mentionne que des expériences sur ces marchés existent.

### Priorité D — Scalping session/range avec modèle de coûts explicite (V03)
**Pourquoi :** plusieurs vendeurs mettent en avant des filtres d'horaire, de spread et de volatilité, mais leurs règles exactes ne sont pas entièrement publiques. Cette famille peut servir à formuler une hypothèse indépendante, pas à reconstruire un robot privé.  
**Blocage :** sélectionner le marché (Forex, XAUUSD ou crypto) ; l'exécution et les frais sont très différents. Le moteur actuel doit réellement supporter la granularité et les données de ce marché avant de programmer l'étude.

### Hors priorité immédiate — grid/DCA, IA propriétaire et HFT (V08/V09/V12)
- Grid/DCA : le risque peut augmenter en cas de mouvement prolongé contre la position ; ne pas se laisser séduire par des petites prises de profit sans examiner l'exposition maximale et les pertes rares.
- IA propriétaire : sans règles, jeux de variables et données d'entraînement accessibles, on ne peut pas « retrouver leur algorithme ». Une baseline indépendante et interprétable est la seule piste raisonnable.
- HFT : pas un test fiable dans un moteur de bougies si on ne modélise pas carnet, latence, priorité et taux de remplissage.

## 4. Grille de viabilité à appliquer avant de retenir une stratégie

Ne pas donner une note de « rentabilité » à partir de la page commerciale. Pour chaque future candidate, compléter cette grille avant d'écrire le test :

| Critère | Question à documenter | Condition minimale avant test |
|---|---|---|
| Hypothèse économique | Pourquoi le signal pourrait exister ? Qui crée l'effet ? | Mécanisme précis et réfutable |
| Règles reproductibles | Deux personnes coderaient-elles la même logique ? | Entrée/sortie/stop/horaires déterministes |
| Données | Historique, quote bid/ask, calendrier, univers daté disponibles ? | Couverture et qualité contrôlées |
| Exécution/coûts | Le modèle reproduit-il spread, frais, slippage, funding et gaps ? | Coûts propres au marché et scénarios de stress |
| Dédoublonnage | La règle exacte a-t-elle déjà été testée ? | Référence aux fiches ou mention explicite « à vérifier » |
| Surapprentissage | Nombre de variantes explorées ? test final encore intact ? | Séparation chronologique et journal des essais |
| Robustesse | Le résultat dépend-il d'une année, d'un actif ou d'un réglage ? | OOS, walk-forward, voisins préétablis, coûts ×2 |
| Valeur nette | L'espérance nette reste-t-elle positive hors échantillon ? | Décision basée sur les résultats du moteur, jamais sur une annonce commerciale |

## 5. Conclusion et prochaines actions

**Les dix fournisseurs ne révèlent pas dix stratégies inédites.** Ils se regroupent surtout en quelques familles récurrentes : SMC/liquidité, cassure swing, scalping temporel, rebond/pullback actions, effets calendaires, mean reversion, grid/DCA, signaux IA, filtre événementiel, risk wrapper prop firm et HFT.

Ordre de travail recommandé :
1. Lire les détails de l'historique actions/indices référencés dans la synthèse, pour vérifier V05 et V04.
2. Comparer les règles de V01 avec les fiches/protocoles de cassure et de retours à la moyenne déjà existants.
3. Choisir au plus une hypothèse nouvelle ou un approfondissement distinct, figer les règles et les coûts, puis la garder en attente du moteur de backtest.
4. Mettre à jour la synthèse et les registres crypto/actions uniquement après vérification des doublons et des résultats ; conserver les résultats négatifs.

**Aucun backtest n'a été exécuté par cette veille.** Aucune rentabilité future n'est affirmée. Les prix de robots, classements de fournisseurs et chiffres commerciaux ne sont pas utilisés comme preuve d'avantage économique.
