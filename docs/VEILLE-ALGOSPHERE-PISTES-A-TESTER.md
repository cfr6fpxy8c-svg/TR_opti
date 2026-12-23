# Veille AlgoSphere — pistes de recherche indépendantes pour TR_opti

**Créé le :** 23 décembre 2026  
**Statut :** veille exploratoire. Aucun backtest n'a été exécuté pour cette fiche.  
**Objectif :** transformer les informations publiques sur AlgoSphere en questions de recherche indépendantes, traçables et codables pour TR_opti, sans payer leur formation et sans prétendre connaître leurs robots privés.

> **Important :** « AlgoSphere présente X » signifie que son offre publique mentionne X. Cela ne prouve ni que la stratégie est rentable, ni que les règles proposées ci-dessous sont celles de leurs robots. Toutes les règles opérationnelles décrites sont des hypothèses indépendantes à étudier, pas une reconstruction du code privé d'AlgoSphere.

## 1. Éléments publics vérifiés

Les pages publiques d'AlgoSphere mentionnent :
- un robot ICT/SMC ;
- un robot de scalping de l'or présenté sous le nom Gold Scalper Trading EA dans une publication LinkedIn du fondateur ;
- des robots adaptés aux contraintes de prop firms ;
- des robots HFT/arbitrage ;
- des outils propriétaires nommés Optimizer/Spherizer ;
- 13 agents IA qui, selon leur page de services, participent notamment à la génération de stratégies, au backtesting et à la veille de marché ;
- une bibliothèque annoncée d'environ 30 robots EX4/EX5 et un module de création de robots.

Sources consultées le 23 décembre 2026 :
- [Site officiel AlgoSphere](https://algosphere.fr/) — catégories de services et chiffres déclarés par l'entreprise.
- [Services AlgoSphere](https://algosphere.fr/nos-services) — agents IA, robots prop firm, bibliothèque de robots et outils.
- [CGV AlgoSphere](https://algosphere.fr/cgv) — certains robots sont développés par AlgoSphere et d'autres par des tiers ; aucune performance n'est garantie et les contenus propriétaires sont protégés.
- [Profil LinkedIn du fondateur — publication Gold Scalper Trading EA](https://fr.linkedin.com/in/antoine-bussiere-5a2814324) — mentionne un robot de scalping de l'or, sans présenter un cahier de règles complet dans le contenu accessible consulté.

**Ce qui n'est pas publié dans ces sources :** les règles exactes d'entrée/sortie, le code, les paramètres privés, le modèle de coûts et un historique complet de performance hors échantillon de ces robots. Les chiffres commerciaux concernant les stratégies testées ou robots analysés sont des déclarations de l'entreprise, pas une validation indépendante.

## 2. Dédoublonnage initial avec TR_opti

La référence de départ est [docs/SYNTHESE-RECHERCHE.md](SYNTHESE-RECHERCHE.md). Elle récapitule de nombreuses recherches crypto : cassures, filtres de volume et EMA, momentum, retour à la moyenne, ATR et variantes, régimes de volatilité, multi-timeframes, sorties, allocation, frais, financement, retard, liquidité et contrôle du drawdown. Elle mentionne également des expérimentations sur d'autres marchés, dont les actions et indices intraday.

Spécifications actions déjà présentes :
- [ORB actions US](STRATEGIE-ACTIONS-ORB-SPEC.md) ;
- [Momentum relatif intraday actions US](STRATEGIE-ACTIONS-US-RELATIVE-STRENGTH-SPEC.md).

Les familles déjà explorées ne doivent pas être rebaptisées « nouvelles » à cause d'un seuil, d'un timeframe ou du nom ICT/SMC. Une candidate n'est distincte que si ses règles et sa question de recherche le sont réellement. La synthèse sert au dédoublonnage initial ; lorsqu'elle ne décrit pas une règle précise, il faut la classer « à vérifier » plutôt que supposer qu'elle n'a jamais été étudiée.

## 3. Catalogue des pistes à explorer

### ALG-01 — ICT/SMC rendu mécanique : balayage de liquidité → changement de structure → retest FVG

**Priorité initiale : élevée, après contrôle des doublons.**  
**Statut : CANDIDATE_UNTESTED** pour cette spécification précise ; nouveauté absolue non garantie.  
**Source d'inspiration publique :** AlgoSphere référence un robot ICT/SMC. Les règles ci-dessous sont notre proposition indépendante, pas les règles connues de leur robot.

**Question :** une séquence de balayage d'un niveau connu, réintégration, rupture de microstructure puis retest d'une zone de déséquilibre apporte-t-elle un signal net des coûts au-delà d'une simple cassure ou d'un filtre de tendance ?

**Règles de départ à figer avant backtest :**
1. **Univers initial :** BTC/USDT et ETH/USDT perpétuels, évalués séparément. Signal M5, bougies clôturées uniquement. Une variante XAUUSD ne viendra qu'avec des données et un moteur adaptés.
2. **Niveaux :** plus haut/plus bas de la session précédente et du jour précédent, calculés sans données futures. Fixer la définition de session et les fuseaux.
3. **Balayage :** le prix dépasse un niveau d'au moins un tick, puis une bougie M5 clôture à nouveau à l'intérieur.
4. **Confirmation structurelle :** dans les cinq bougies suivantes au maximum, une clôture casse le dernier swing opposé. Définir le swing par un fractal de deux bougies de chaque côté ; sa confirmation n'est disponible qu'après clôture de ces bougies.
5. **FVG/déplacement :** définir la FVG à partir de trois bougies clôturées ; le corps de la bougie centrale dépasse la médiane des 20 corps précédents. Prévoir une ablation sans ce filtre.
6. **Entrée :** premier prix disponible après retest de la FVG au cours des cinq bougies M5 suivantes ; la zone expire ensuite.
7. **Stop et sortie :** stop au-delà de l'extrême du balayage avec tampon préétabli. Sortie soit au prochain niveau de liquidité opposé, soit à une cible en R fixée avant test, dans deux variantes distinctes.
8. **Risque :** risque faible et fixe, aucune martingale ni pyramide, une position par actif. Appliquer le funding réel ou documenter la limite des données.
9. **Coûts :** commission, spread, slippage, funding et impact ; ne pas supposer que le prix de clôture d'une bougie constitue un fill garanti.

**Dédoublonnage :**
- **Proches :** cassures, EMA/momentum, filtres multi-timeframes et retour à la moyenne sont déjà présents dans la synthèse.
- **Différence candidate :** l'enchaînement précis « balayage d'un niveau préétabli + clôture de réintégration + rupture de swing confirmée + retest » est différent d'une cassure de canal seule.
- **Décision :** garder comme candidate distincte provisoire uniquement si la vérification des règles exactes dans la synthèse et les fiches historiques ne trouve pas le même enchaînement. Sinon, classer comme doublon ou ablation d'une famille existante.

**Tests futurs :** référence simple de cassure sur les mêmes données ; retrait successif du balayage, de la confirmation et de la FVG ; validation chronologique hors échantillon ; coûts ×2 ; stabilité par actif et régime.

### ALG-02 — Scalping indépendant de l'or avec filtre de session et de volatilité

**Priorité initiale : moyenne.**  
**Statut : NEEDS_MORE_EVIDENCE pour le robot AlgoSphere ; CANDIDATE_UNTESTED pour une stratégie indépendante à définir.**  
Une publication publique mentionne le Gold Scalper Trading EA, mais aucune règle complète accessible n'a permis de connaître sa logique. Cette piste ne reproduit donc pas leur robot.

**Question :** un modèle de scalping de l'or qui n'autorise les trades que lorsque la liquidité et l'amplitude sont suffisantes peut-il conserver une espérance nette positive après spread et slippage ?

**Version de recherche indépendante :**
- Marché : XAUUSD, avec données horodatées et exécutions bid/ask de qualité suffisante.
- Signal : M5, décision après clôture d'une bougie.
- Sessions : définir ex ante les plages de Londres et New York et gérer les changements d'heure.
- Filtrage : écarter les périodes où le spread dépasse un plafond préenregistré ou si l'ATR court se situe hors de bornes définies sur les données de développement uniquement.
- Comparer une stratégie de cassure-retour d'un range de session à un témoin sans trade ; ne sélectionner pas les paramètres en fonction du seul meilleur résultat.
- Stop au-delà du niveau d'invalidation structurel ; taille calculée par risque monétaire fixe ; sortie avant la fin de la fenêtre ; aucun overnight au départ.
- Coûts : spread variable, slippage, commission, latence, élargissement pendant les annonces économiques et qualité des données du courtier.

**Dédoublonnage :**
- **Proches :** les cassures sont très étudiées dans TR_opti ; l'ORB actions utilise aussi une logique de range d'ouverture.
- **Différence potentielle :** XAUUSD, horaires spécifiques, modélisation bid/ask et spreads changeants. Il s'agit de conditions de marché spécifiques, pas d'une preuve de nouveauté rentable.
- **Décision :** faible priorité tant que TR_opti ne dispose pas d'une source fiable XAUUSD et d'un modèle d'exécution adapté. Ne pas présenter cette piste comme une reproduction du Gold Scalper.

### ALG-03 — ICT/SMC pour actions US intraday

**Priorité initiale : moyenne, après ALG-01.**  
**Statut : CANDIDATE_UNTESTED pour cette adaptation précise ; à dédoublonner avec les résultats actions résumés.**

**Question :** les balayages des plus hauts/bas de la veille ou de l'ouverture, suivis d'un retour et d'une rupture confirmée de microstructure, ajoutent-ils une information à l'ORB et au momentum relatif déjà spécifiés ?

**Règles candidates :**
- Univers d'actions ordinaires liquides NYSE/Nasdaq, univers historique point-in-time et gestion des titres radiés ; long-only pour la première étude.
- Barres de 5 minutes. N'utiliser que le plus haut/bas de la veille et les niveaux d'ouverture déjà connus à l'instant du signal.
- Définir les plages d'ouverture et les fenêtres de trading ex ante ; aucune position overnight.
- Signal long : balayage du plus bas d'ouverture ou de la veille, clôture de retour au-dessus du niveau, puis clôture confirmant une rupture du dernier swing baissier ; entrée seulement au prochain prix exécutable. Garder les shorts hors première version ou les traiter dans une étude séparée.
- Stop au-delà de l'extrême du balayage ; sortie sur niveau opposé préétabli ou cible en R gelée avant test ; limites de positions et risque conservateurs.
- Comparer à l'ORB et au momentum relatif sur les mêmes dates, tickers, coûts et règles de taille.

**Dédoublonnage :**
- **Proches :** ORB, momentum relatif et expériences « actions et indices intraday » sont déjà mentionnés dans la synthèse.
- **Différence candidate :** fausse cassure puis réintégration du niveau, suivie d'un changement de structure, au lieu de poursuivre une cassure.
- **Décision :** ne garder que si la règle complète n'est pas déjà présente dans les expériences actions ; sinon, l'étudier comme ablation d'une stratégie existante.

### ALG-04 — Réaction aux annonces économiques : filtrer le bruit ou capter l'expansion après annonce

**Priorité initiale : moyenne à faible.**  
**Statut : CANDIDATE_UNTESTED pour la question proposée ; aucune source consultée n'établit qu'il s'agit d'un robot AlgoSphere spécifique.**

**Question :** les annonces programmées créent-elles une fenêtre de volatilité permettant une entrée après confirmation, sans que spread et slippage n'absorbent l'avantage ?

**Règles candidates :**
- Utiliser un calendrier horodaté des annonces, avec classification par importance, disponible point-in-time.
- Étudier d'abord un seul marché (XAUUSD ou BTC/USDT) ; ne pas agréger les résultats de plusieurs marchés.
- Variante A : aucune position dans une fenêtre préétablie avant/après annonce, comme contrôle du risque événementiel.
- Variante B : après l'annonce, attendre la clôture d'une bougie M5 ; ne prendre en compte qu'une cassure confirmée du range post-annonce, avec entrée au prochain prix disponible, stop derrière le range et sortie temporelle prédéfinie.
- Inclure les ordres non exécutés, gaps et spread élargi ; utiliser des données fines autour des annonces.
- Mesurer la contribution incrémentale par rapport à une stratégie identique hors fenêtres d'annonce.

**Dédoublonnage :**
- **Proches :** cassures, expansion de volatilité, filtres temporels et coûts sont déjà explorés par morceaux.
- **Différence candidate :** événement macro planifié comme variable de conditionnement.
- **Décision :** tester seulement si un calendrier économique point-in-time et des données d'exécution fiables sont disponibles.

### ALG-05 — Mode prop firm : stratégie sous contraintes de pertes maximales

**Priorité initiale : moyenne ; étude de contraintes plutôt qu'une nouvelle stratégie.**  
**Statut : piste à étudier avec une stratégie existante ; les contrôles de risque sont déjà abordés dans TR_opti.**

**Question :** une stratégie déjà spécifiée survit-elle aux règles d'un challenge (drawdown quotidien, drawdown total/trailing, heures de trading, risque agrégé) sans modifier le signal après observation des résultats ?

**Plan testable :**
- Choisir une prop firm précise et archiver ses règles publiques datées ; ne pas supposer de règles universelles.
- Réutiliser une candidate existante (ORB actions, momentum relatif actions ou candidate crypto compatible), sans modifier son signal dans la comparaison initiale.
- Ajouter une couche de risque simulée : arrêt des nouvelles entrées à la limite quotidienne ; suivi exact du drawdown selon les règles ; respect des limites et contraintes d'horaires ; absence de martingale.
- Comparer stratégie de base et stratégie sous contraintes : violations, drawdown, pertes maximales, durée et frais. N'estimer une probabilité de réussite du challenge que selon un protocole statistique défini.
- Simuler précisément le type de drawdown (balance/equity, statique/trailing), ses resets et ses règles officielles.

**Dédoublonnage :**
- **Proches :** réduction du drawdown, gestion du risque, limites d'exposition et stratégies de capital sont dans la synthèse.
- **Différence candidate :** contraintes contractuelles exactes d'un challenge ; cela n'est pas un edge prédictif en soi.
- **Décision :** utile pour tester la robustesse opérationnelle d'une stratégie, pas une nouvelle stratégie alpha.

### ALG-06 — Sélection multi-robots basée sur la robustesse hors échantillon

**Priorité initiale : moyenne-faible.**  
**Statut : à vérifier, car diversification et allocation ont déjà été étudiées.**

**Question :** une sélection/pondération fondée sur la stabilité hors échantillon et la corrélation des pertes peut-elle améliorer la robustesse par rapport à un poids statique ?

**Hypothèse indépendante :**
- Inclure seulement des stratégies dont les signaux et résultats sont établis sans données futures.
- Calculer les corrélations sur P&L hors échantillon, avec un délai de décision explicite et un budget de risque total.
- Comparer poids constant, plafond de corrélation et sélection par stabilité rolling ; geler les fenêtres avant test.
- Utiliser les mêmes stratégies, périodes, coûts et niveaux de risque ; inclure des périodes où les corrélations augmentent en crise.

**Dédoublonnage :**
- **Proches :** poches d'allocation, portefeuille multi-actifs/ETF, places/renforts et limites d'exposition sont déjà couverts.
- **Différence potentielle :** règle de sélection dynamique par stabilité et corrélation, si elle n'a pas déjà été testée précisément.
- **Décision :** pas prioritaire avant d'avoir plusieurs stratégies individuelles solides ; éviter d'optimiser une allocation sur des stratégies dont l'espérance nette n'est pas établie.

### ALG-07 — Machine learning pour filtrer les régimes, comparé à des règles simples

**Priorité initiale : faible à moyenne.**  
**Statut : NEEDS_MORE_EVIDENCE.** Le site mentionne des agents IA pour générer et tester des stratégies, mais ne publie pas une méthode de signal ML précise.

**Question :** un classifieur de régimes entraîné uniquement sur le passé apporte-t-il une valeur hors échantillon supérieure aux filtres simples ?

**Version d'étude indépendante :**
- Définir les variables, labels, horizon de prédiction et décision de trade à partir de données disponibles à chaque instant.
- Commencer par un modèle simple et interprétable (régression logistique ou arbre limité) et une baseline de règles fixes sur les mêmes entrées.
- Entraîner seulement dans les fenêtres de développement ; validation walk-forward ; figer les transformations dans chaque fenêtre et purger les recouvrements d'horizon si nécessaire.
- Mesurer l'amélioration de l'espérance nette, du drawdown et de la stabilité hors échantillon après coûts, pas seulement l'accuracy brute.
- Comptabiliser le nombre d'essais et rejeter si l'avantage disparaît avec des coûts un peu plus élevés ou dans les périodes suivantes.

**Dédoublonnage :**
- **Proches :** filtres de régime ATR, EMA, momentum et interactions de paramètres figurent dans la synthèse.
- **Différence candidate :** un modèle statistique préenregistré peut apporter une valeur, mais il n'est pas nouveau s'il ne fait que réapprendre une EMA/ATR.
- **Décision :** piste méthodologique, pas signal principal ; priorité conditionnée à la qualité des données et à une méthode anti-surapprentissage fiable.

### ALG-08 — Arbitrage HFT / microstructure

**Priorité : basse ; à mettre en attente.**  
**Statut : NEEDS_MORE_EVIDENCE et dépendant des capacités du moteur.**

AlgoSphere annonce des robots HFT/arbitrage, mais les sources consultées ne précisent ni les marchés, ni les venues, ni la latence, ni les règles. Ne pas supposer que nous connaissons leur approche.

**Préconditions minimales :**
- données de carnet ou quotes bid/ask historisées, synchronisées, granularité fine et horodatages fiables ;
- frais maker/taker, files d'attente, taux d'exécution partielle, latence, rejets, slippage, impact et limites de position ;
- simulation réaliste de priorité dans le carnet, sans fills optimistes ;
- test de rentabilité nette puis stress sur latence, frais et taux de fill.

La synthèse couvre déjà certains coûts, délais, liquidité et financement, mais ce n'est pas équivalent à tester un arbitrage HFT avec carnet. **Ne pas implémenter ni tester dans un moteur limité à des bougies** si les données et le modèle d'exécution sont absents.

### ALG-09 — Optimisation robuste des paramètres et des stratégies

**Priorité : ne pas traiter comme une nouvelle stratégie.**  
**Statut : famille très proche des recherches déjà réalisées.**

AlgoSphere annonce des outils d'optimisation propriétaires. Les détails d'Optimizer/Spherizer ne sont pas publics dans les éléments consultés ; nous ne cherchons ni à les reproduire ni à supposer leurs méthodes.

**Question admissible pour TR_opti :** une procédure de sélection multi-objectif préenregistrée (espérance nette, drawdown, stabilité en voisinage, coûts ×2, plusieurs périodes) donne-t-elle des candidats plus robustes qu'un simple maximum de performance historique ?

**Dédoublonnage :** la synthèse décrit déjà des voisins de paramètres, tests de robustesse et interactions, avec des pics fragiles. Ne pas créer un candidat « AlgoSphere optimizer » uniquement parce qu'ils vendent un outil. Conserver cette piste comme amélioration de méthode si une lacune précise est identifiée.

## 4. Classement recommandé

| Rang | Piste | Valeur potentielle pour TR_opti | Principal obstacle |
|---:|---|---|---|
| 1 | ALG-01 — SMC mécanique, balayage + structure + retest | Question assez précise à distinguer d'une cassure standard | Concepts discrétionnaires, risque de doublon |
| 2 | ALG-03 — SMC actions US intraday | Peut compléter ORB/momentum relatif si le motif n'est pas déjà étudié | Résultats actions historiques à vérifier finement |
| 3 | ALG-04 — annonces économiques | Question événementielle différente | Spread/slippage et données événementielles |
| 4 | ALG-05 — contraintes de prop firm | Étude opérationnelle utile | Pas un alpha nouveau ; règles propres à chaque firme |
| 5 | ALG-02 — scalping indépendant XAUUSD | Couvre le domaine public du Gold Scalper sans copier le robot | XAUUSD et exécution hors périmètre actuel |
| 6 | ALG-06 — allocation selon robustesse/corrélation | Pourrait améliorer le portefeuille si des stratégies individuelles sont solides | Allocation déjà explorée |
| 7 | ALG-07 — ML de régime | Vérifie la valeur ajoutée du ML contre des baselines | Surapprentissage et proximité des filtres existants |
| 8 | ALG-08 — HFT/arbitrage | Distinct d'une stratégie bougies | Pas prioritaire sans carnet et simulateur d'exécution |
| 9 | ALG-09 — optimisation robuste | Amélioration possible du processus | Très proche des études de robustesse déjà réalisées |

## 5. Règles à respecter avant de passer au moteur

1. **Aucun backtest avant connexion du moteur.** Les pistes de cette fiche sont de la recherche et de la formalisation uniquement.
2. Avant de promouvoir une piste en proposition quotidienne, comparer sa règle exacte à la synthèse et à la fiche/proposition la plus proche. Indiquer : déjà testé, documenté mais non testé, doublon probable ou détails à vérifier.
3. Une hypothèse par campagne : règles, marchés, paramètres, benchmark, données, coûts et critères de décision gelés avant observation des résultats.
4. Ne pas inventer de chiffres de performance et ne pas conclure sur une capture isolée, une vidéo marketing ou un compte de démonstration.
5. Conserver les échecs ; ne pas recycler une stratégie rejetée comme nouvelle en changeant seulement les paramètres.
6. Séparer les marchés : un résultat sur XAUUSD ne valide pas BTC/USDT ou les actions US, et inversement.
7. Propriété intellectuelle : utiliser uniquement les informations publiques et des règles indépendamment conçues ; ne pas chercher à obtenir ou copier les fichiers, paramètres privés, code ou contenus réservés d'AlgoSphere. Ne pas reproduire leur interface ni présenter TR_opti comme associé à leur méthodologie.
8. Aucun commit additionnel ni déploiement implicite à partir d'une alerte quotidienne ; les modifications de stratégie active, les ordres réels et les secrets restent hors de ce périmètre.

## 6. Décision de cette fiche

**Priorité de recherche proposée : ALG-01**, mais seulement après comparaison de la séquence exacte avec les stratégies et résultats résumés dans docs/SYNTHESE-RECHERCHE.md. ALG-03 vient ensuite si son dédoublonnage actions est satisfaisant.

Cette fiche ne démontre ni que les robots AlgoSphere sont rentables ni que les hypothèses proposées le seront. Son objectif est de transformer des éléments publics en questions de recherche indépendantes, traçables et suffisamment précises pour être codées plus tard.
