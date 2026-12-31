# Univers sectoriel de recherche — actions US liées à l’IA et à ses infrastructures

**Version :** 1.0  
**Date de cadrage :** 31 décembre 2026  
**Statut :** univers de recherche à valider sur la qualité des données ; aucune stratégie ci-dessous n’est implémentée, backtestée ou déclarée rentable.

> Ce document constitue une liste de surveillance pour la recherche algorithmique, pas une liste d’achats ni une recommandation d’allocation. La présence d’une entreprise dans l’univers ne signifie pas que son action est intéressante au prix actuel.

## 1. Principe de sélection

Commencer par les chaînes de valeur économiques, puis sélectionner les actions réellement tradables dans chaque chaîne, puis formaliser une hypothèse de stratégie. Ne pas partir du seul ticker à la mode.

L’IA peut générer de la demande pour les accélérateurs, la mémoire, les équipements de fabrication, les réseaux, la distribution électrique et le refroidissement. Cependant, la croissance des dépenses ne se traduit pas automatiquement en rendement boursier : les anticipations, les valorisations, la concurrence, les contraintes d’approvisionnement, les financements et les attentes déjà intégrées aux cours peuvent dominer le mouvement.

Repères documentaires de cadrage :
- NVIDIA, résultats du trimestre clos le 25 octobre 2026, publiés le 17 novembre 2026 : chiffre d’affaires total de 115,8 Md$ et chiffre d’affaires Data Center de 107,6 Md$, en hausse de 110 % sur un an. Source primaire : https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx
- Reuters, 31 décembre 2026 : le marché a terminé l’année avec des doutes sur la durabilité des investissements IA financés par dette et sur leur rentabilité ; l’article rapporte également une forte dispersion des résultats boursiers parmi les semi-conducteurs. Cette information illustre le risque d’écart entre croissance opérationnelle et rendement de l’action, mais ne valide ni ne réfute une stratégie de trading. Source : https://www.reuters.com/business/wall-st-set-weakest-year-since-2022-ai-jitters-rate-hikes-dent-appetite-2026-12-31/
- Dans l’AI Investment Tracker du 20 novembre 2026, Danske Bank identifie l’énergie, le raccordement au réseau, les transformateurs et les équipements électriques parmi les contraintes potentielles de construction des centres de données. Source de contexte, et non preuve de rentabilité : https://research.danskebank.com/link/AIinvestmenttrackerNovember2026201126/$file/AI%20investment%20tracker%20November%202026_201126.pdf

## 2. Univers V1 : fournisseurs centraux de l’infrastructure IA

Ces groupes constituent le premier univers à auditer. Les tickers sont des candidats de recherche, et non des achats conseillés. Le classement ne préjuge pas du meilleur rendement attendu.

| Groupe | Tickers candidats | Rôle économique | Catalyseurs observables | Risques à documenter |
|---|---|---|---|---|
| Accélérateurs et silicium spécialisé | NVDA, AMD, AVGO, MRVL | GPU/accélérateurs, puces personnalisées, interconnexion et silicium spécialisé | Résultats, prévisions, annonces de produits, volumes et annonces clients | Concurrence des puces maison, concentration clients, exportations, transitions produits, attentes élevées |
| Mémoire | MU | DRAM/HBM et mémoire pour serveurs | Résultats, prix/mix mémoire, capacités et prévisions | Cyclicité, hausse de capacité, retournement des prix mémoire |
| Fonderie et équipements de fabrication | TSM, ASML, AMAT, LRCX, KLAC | Fabrication avancée, lithographie, dépôt/gravure et contrôle des procédés | Dépenses d’investissement, carnet de commandes, utilisation des capacités et guidance | Délais, intensité capitalistique, géopolitique, cycle semi-conducteurs |
| Réseaux et optique de centres de données | ANET, AVGO, MRVL, CIEN, COHR, LITE | Réseaux Ethernet haut débit, transport optique, composants optiques et interconnexion | Commandes, résultats, feuilles de route réseau, dépenses des hyperscalers | Concentration clients, concurrence, changements d’architecture, volatilité des commandes |
| Alimentation électrique, gestion d’énergie et refroidissement | VRT, ETN, GEV, PWR, HUBB | UPS, distribution électrique, équipements de réseau, construction et infrastructures critiques | Carnets de commandes, backlog, délais, capex des centres de données et dépenses réseau | Retards de projets, capacité industrielle, coûts des composants, cyclicité et valorisation |
| Production d’électricité exposée à la demande des centres de données — sous-groupe secondaire | CEG, VST | Production et fourniture d’électricité ; exposition indirecte à la croissance de charge | Contrats d’approvisionnement, prix de l’électricité, capacité et annonces clients | Réglementation, prix de l’énergie, événements météo, structure des marchés régionaux |

### Valeurs de demande / catalyseurs — à surveiller en parallèle

MSFT, AMZN, GOOGL, META et ORCL sont des clients/constructeurs de plateformes et des sources potentielles d’informations sur les investissements en centres de données. Les changements de capex ou de guidance de ces entreprises peuvent servir de variables événementielles pour étudier une réaction de leurs fournisseurs. Elles sont aussi des actions possibles dans l’univers, mais leurs activités diversifiées ne permettent pas de les traiter comme des fournisseurs « purs » d’infrastructure IA.

### Deuxième cercle, à ouvrir après la V1

- **Cybersécurité et protection des infrastructures :** PANW, CRWD, FTNT.
- **Télécoms et tours :** TMUS, T, VZ, AMT, CCI. Traiter séparément les opérateurs, les tours et les fournisseurs de réseaux ; ne pas assimiler leurs moteurs économiques.
- **Robotique et automatisation :** SYM, TER, ROK.
- **Informatique quantique :** IONQ, QBTS, RGTI. Liste d’observation spéculative seulement. Ne pas les mélanger au noyau IA sans contrôler liquidité, spread, historique disponible, dilution/financement et risques de gaps.

L’ajout de titres du deuxième cercle doit être motivé par une question de recherche distincte et une qualité de données suffisante, pas par l’actualité seule.

## 3. Portes obligatoires avant qu’un titre puisse être tradé par une stratégie

1. Confirmer l’instrument exact, la place de cotation, la classe d’action et le traitement des ADR éventuels.
2. Appliquer le filtre initial existant de l’étude de momentum relatif : action ordinaire, prix de clôture précédent au moins 10 USD, médiane du dollar-volume sur les 20 séances précédentes au moins 20 M USD, et historique suffisant. Tout changement doit être préenregistré avant le test.
3. Vérifier les bougies OHLCV intraday, timestamps en heure de New York, calendrier de séance, ajustements de splits/dividendes, suspensions, changements de ticker, radiations historiques et biais de survivance.
4. Quantifier spread, slippage, commissions, données manquantes, impact potentiel et change EUR/USD si le résultat est reporté en euros.
5. Pour les événements, conserver le timestamp public de l’annonce et les chiffres réellement connus à cet instant. Interdire l’usage d’une guidance, d’un consensus ou d’un communiqué publié après le signal.
6. Éviter qu’un secteur entier soit représenté uniquement par un seul titre ou une seule période. Rapporter les résultats par titre, secteur, régime de volatilité et période.

## 4. Stratégies de recherche reliées aux secteurs

### STRAT-US-AI-01 — ORB filtré par secteur

**Statut :** approfondissement d’une famille déjà spécifiée, pas une nouvelle stratégie indépendante.  
**Base :** [spécification ORB existante](../../docs/STRATEGIE-ACTIONS-ORB-SPEC.md).

Appliquer la même règle ORB de référence aux groupes V1, sans modifier simultanément le timing, le stop et les sorties. Tester successivement : (a) ORB de base ; (b) filtre de régime/force du marché ; (c) filtre de force relative du titre contre son benchmark sectoriel ; (d) combinaison des filtres. Un filtre est conservé seulement s’il apporte une amélioration mesurée hors échantillon, nette de coûts.

Question : la sélection des fournisseurs IA et un filtre sectoriel améliorent-ils la qualité des cassures par rapport à l’univers général d’actions liquides ?

### STRAT-US-AI-02 — Momentum relatif intraday au sein de la chaîne IA

**Statut :** extension sectorielle d’une spécification existante, à ne pas déclarer nouvelle sans différence formelle.  
**Base :** [spécification momentum relatif intraday](../../docs/STRATEGIE-ACTIONS-US-RELATIVE-STRENGTH-SPEC.md).

Comparer, sur des barres de 5 minutes, la sélection des titres les plus forts par rapport à SPY avec une sélection qui mesure également la force du titre contre son groupe sectoriel/chaîne de valeur. Comparer les signaux, rotations, coûts et concentration. Les benchmarks sectoriels peuvent servir de filtres seulement si leurs séries historiques sont fiables ; ils ne sont pas automatiquement des instruments tradés.

Question : le filtre sectoriel isole-t-il une force spécifique à l’action, ou ne fait-il que reproduire le mouvement général du marché/secteur ?

### STRAT-US-AI-03 — Transmission d’un choc de capex hyperscaler vers les fournisseurs

**Statut :** candidat de recherche non testé ; données événementielles à vérifier.

Quand MSFT, AMZN, GOOGL, META ou ORCL publie des résultats ou une nouvelle guidance de capex, étudier si la surprise par rapport à l’information disponible avant l’annonce est suivie d’une réaction exploitable chez les fournisseurs concernés. L’hypothèse n’est pas « l’annonce est positive, donc acheter tous les fournisseurs » : elle exige une confirmation par le prix, le volume, la force relative et la liquidité du titre concerné.

Formalisation à construire avant tout test :
- conserver l’heure exacte de publication et distinguer avant ouverture, pendant séance et après clôture ;
- définir la surprise mesurée (valeur publiée versus consensus horodaté) et le mécanisme de transmission fournisseur/segment ;
- définir une fenêtre et un benchmark avant de regarder les résultats ;
- comparer un signal événementiel seul à un témoin prix/volume, puis au signal avec confirmation sectorielle ;
- pour le prototype intraday, ne conserver aucune position après la clôture ;
- inclure les annonces négatives, les réponses nulles et les cas où la relation fournisseur n’est pas suffisamment directe.

**Blocage possible :** absence de consensus de capex horodaté, d’historique événementiel propre ou de mapping fiable entre annonce et fournisseurs. Ne jamais remplacer ces données par une interprétation rétrospective des nouvelles.

### STRAT-US-AI-04 — Réaction aux résultats du fournisseur

**Statut :** candidat à approfondir, règles exactes et preuves directes à établir.

Étudier les fournisseurs qui publient leurs propres résultats : surprise de bénéfice/chiffre d’affaires, changement de guidance, puis réaction intraday avec confirmation de prix et de volume. Séparer explicitement l’effet de surprise fondamentale de l’ORB déjà spécifié. Une nouvelle condition doit être évaluée par ablation ; éviter d’optimiser les seuils sur l’ensemble de l’historique.

### STRAT-US-AI-05 — Rotation multi-secteurs

**Statut :** phase ultérieure, pas prioritaire avant l’audit des données.

Classer périodiquement les chaînes accélérateurs, mémoire, équipement, réseau/optique, puissance/refroidissement, cybersécurité et télécoms selon une mesure de force relative prédéfinie. Cette approche peut devenir un horizon swing différent de l’intraday ; ne pas la mélanger dans le même backtest sans préciser horizon, exposition overnight, coûts et benchmark.

## 5. Ordre de travail recommandé

1. Figer et auditer ce noyau sectoriel ainsi que les symboles réellement couverts par les données.
2. Rejouer les spécifications ORB et momentum relatif existantes sur un univers comparable, puis mesurer l’apport marginal des filtres sectoriels.
3. Étudier en parallèle la disponibilité et la qualité des données de capex/earnings pour STRAT-US-AI-03.
4. Ne formaliser STRAT-US-AI-03 et STRAT-US-AI-04 comme stratégies codables qu’après définition du calendrier, des signaux, des contrôles et des témoins.
5. N’effectuer aucun backtest avant connexion du moteur ; aucun résultat n’est fourni par ce document.

## 6. Décision actuelle

- **Priorité sectorielle :** accélérateurs et silicium spécialisé, mémoire, fabrication/équipements, réseau/optique, alimentation/refroidissement.
- **Première famille à vérifier :** application sectorielle et ablations des stratégies ORB et momentum relatif déjà spécifiées, afin d’éviter de multiplier prématurément les familles.
- **Piste différenciante à documenter :** transmission d’une surprise de capex hyperscaler vers les fournisseurs, sous réserve de données historiques horodatées.
- **Télécoms classiques et quantique :** veille secondaire ; pas d’élargissement du noyau tant que les tests V1 et les contrôles de liquidité ne le justifient pas.
- **Aucun titre n’est recommandé à l’achat ; aucune stratégie n’est déclarée rentable ou validée.**
