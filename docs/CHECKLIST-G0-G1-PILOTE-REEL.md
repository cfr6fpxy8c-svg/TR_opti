
# Checklist détaillée G0 / G1 — Pilote réel crypto à 500 €

**État de référence :** 29 décembre 2026  
**Périmètre :** préparation d’un pilote unique Binance USDⓈ-M, capital réel maximal de 500 €, sans ordre réel autorisé par cette checklist.  
**Statut initial :** G0 en cours ; G1 non démarrée.  
**Principe :** une gate est PASS uniquement si les preuves sont enregistrées, les critères arrêtés avant la décision et aucun point bloquant ne reste ouvert.

Cette checklist complète la [roadmap du pilote réel](ROADMAP-PILOTE-REEL-2027-01.md). Elle ne remplace ni les rapports de recherche détaillés ni les validations opérationnelles des gates G2 à G7.

## 0. État de départ constaté dans le dépôt

### Ce qui existe déjà

- [x] La roadmap prévoit un candidat unique parmi Trend Opti 2 ATR / 2 ATR et Trend Opti 1,5 ATR / 1,5 ATR, puis un GO/NO-GO explicite.
- [x] Le document **docs/SYNTHESE-RECHERCHE.md** contient une comparaison historique agrégée, les principales hypothèses de coûts et plusieurs avertissements sur le biais de sélection.
- [x] Les portefeuilles papier 2 ATR et 1,5 ATR sont séparés ; les derniers snapshots publics ont un nombre de trades trop faible pour départager les stratégies.
- [x] Le portefeuille optimisé actuel est configuré à 2 % de risque par entrée 4H et 1 % par renfort 1H, avec une limite de levier/exposition historique jusqu’à 5x.
- [x] Le miroir Demo actuel est configuré avec un facteur de taille « scale = 1 », un plafond par ordre de 10 000 USDT et un levier de 5. Il copie la quantité du portefeuille papier multipliée par ce facteur et ne constitue pas un sizing autonome du compte réel.
- [x] Les premiers contrôles de filtres d’ordre existent : quantité minimum, pas de quantité, pas de prix et notionnel minimum/maximum par ordre.

### Écarts et preuves manquantes à ce stade

- [ ] Les rapports détaillés sous **research/results/** et le registre local ne sont pas inclus dans le dépôt public accessible à cet audit. Les totaux de synthèse ne remplacent pas les rapports bruts.
- [ ] La validité d’un véritable échantillon hors sélection / walk-forward pour les deux variantes n’est pas encore prouvée. Le document de synthèse indique que plusieurs périodes ont déjà été examinées de nombreuses fois ; une période simplement étiquetée « récente » n’est donc pas automatiquement un OOS indépendant.
- [ ] Les critères numériques de réussite statistique et le seuil maximal de risque accepté doivent être figés avant de trancher.
- [ ] Le nouveau sizing du pilote n’est pas démontré dans les résultats historiques disponibles.
- [ ] Le sizing d’exécution n’applique actuellement pas, de manière démontrée, l’ensemble des plafonds proposés pour le pilote : risque monétaire après arrondis, risque cumulé de toutes les positions, exposition brute agrégée, limite journalière et coupe-circuit global persistant.
- [ ] Le calcul rReal de l’exécuteur consulté déduit les commissions des fills, mais pas le funding. C’est une correction à suivre principalement dans G4, sans prétendre que le PnL réel net est déjà complètement réconcilié.
- [ ] La roadmap signale aussi des points d’exécution à traiter avant tout réel : arrêt sur échec de l’exécuteur, stop effectivement déclenché, permissions CI/CD et séparation Demo/réel. Ils ne sont pas réputés réglés par G0 ou G1.

---

# G0 — Sélection et gel du candidat

## G0.1 — Périmètre et décisions à figer avant les résultats

- [ ] Confirmer que les deux seuls candidats G0 sont :
  - Trend Opti 2 ATR / 2 ATR ;
  - Trend Opti 1,5 ATR / 1,5 ATR.
- [ ] Exclure explicitement du choix G0 les variantes exploratoires (2/1,5 ATR, changements de canaux/sorties, EMA alternatives et expérience IA adaptative), sauf décision formelle de rouvrir le périmètre. Ne pas élargir la recherche après lecture des résultats.
- [ ] Définir l’univers exact : BTCUSDT, ETHUSDT, XRPUSDT, BNBUSDT et SOLUSDT, ou documenter toute modification avant la comparaison.
- [ ] Geler les règles communes : timeframes 4H et 1H, entrées sur clôture confirmée puis exécution à l’ouverture suivante, canaux d’entrée/sortie, EMA de tendance BTC, volume relatif, filtre funding, stops, renforts, nombre de positions et règles de sortie.
- [ ] Vérifier par comparaison de configuration que les variantes ne diffèrent que par le paramètre voulu — le stop initial 2 ATR contre 1,5 ATR — et lister toute autre différence réelle.
- [ ] Fixer le timeframe de la tendance BTC, la source de prix utilisée par le signal et la source de financement. Ne pas supposer que deux moteurs différents partagent la même configuration.
- [ ] Définir ce que veut dire « capital initial de 500 » pour les rapports : les comparaisons historiques sont en 500 USDT, tandis que le pilote est plafonné à 500 €. Comparer d’abord les rendements, multiples de capital et métriques en R ; ne pas comparer naïvement les montants nominaux en USDT à un budget en euros.
- [ ] Confirmer que l’objectif de 2 M€ est un objectif aspiratif, pas un critère qui permet d’ignorer drawdown, risque de ruine, coût du financement ou robustesse. Aucune variante n’est présélectionnée à partir de sa seule valeur finale.

**Livrable :** tableau « paramètres identiques / seul paramètre testé / toute différence expliquée », daté et versionné.

## G0.2 — Inventaire, accès et traçabilité des preuves existantes

Pour chacune des deux variantes, retrouver les résultats déjà calculés sans relancer le backtest par défaut.

- [ ] Localiser le protocole de campagne, le rapport final, les résultats par actif et les résultats par période.
- [ ] Vérifier que le rapport correspond à la variante réellement annoncée, au moteur correct et au code/contenu de configuration approprié.
- [ ] Enregistrer les chemins de campagne et les identifiants des fichiers bruts ; conserver les résultats échoués et les variantes rejetées, pas seulement le meilleur résultat.
- [ ] Enregistrer au minimum : date de calcul, commit/code version, configuration complète, version du moteur, provenance et bornes des données, empreinte/hash des fichiers d’entrée quand disponible, capital de départ, règle de clôture des positions finales et commande de reproduction.
- [ ] Vérifier les dates exactes et les plages disponibles pour chaque actif. Les périodes comparées doivent être identiques sur les données effectivement utilisables, ou la différence doit être clairement signalée.
- [ ] Confirmer que les valeurs de fin de période incluent les positions ouvertes valorisées ou clôturées selon une règle identique pour les deux variantes.
- [ ] Exporter vers un artefact consultable une synthèse compacte et les références aux preuves détaillées. Les gros fichiers de marché ou secrets ne doivent pas être publiés pour rendre l’audit possible.
- [ ] Si un rapport essentiel manque, ne pas inventer ses métriques et ne pas déclarer la gate PASS sur la seule synthèse.

**Livrable :** manifeste de preuves par variante, avec liens ou références stables, données manquantes et verdict de complétude.

## G0.3 — Équité et intégrité des backtests

- [ ] Vérifier des fenêtres temporelles, actifs, capital initial, réinvestissement des gains, convention de valorisation, fréquence de mark-to-market et fermeture finale identiques.
- [ ] Vérifier qu’aucune donnée future n’est utilisée : seules les bougies clôturées à l’instant du signal, les valeurs d’EMA/ATR/volume alors disponibles et le funding connu à cette date peuvent influencer la décision.
- [ ] Vérifier l’entrée à l’ouverture suivante et la chronologie exacte signal → ordre → stop → sortie ; aucune entrée rétroactive au cours de clôture qui a généré le signal.
- [ ] Examiner la gestion des gaps, des stops franchis entre deux bougies, de l’ordre stop/target si les deux niveaux sont touchés dans une bougie, des bougies manquantes et des prix aberrants.
- [ ] Vérifier le traitement des symboles sans données, des changements de disponibilité, des actifs retirés de cotation et des biais de survivance de l’univers. Documenter les limites si l’univers ne peut pas être reconstitué historiquement.
- [ ] Vérifier que le financement historique est imputé aux bons instants, dans le bon sens long/short et sur une base de notionnel cohérente. Documenter la limite signalée dans la synthèse concernant le funding dû exactement à l’heure d’une observation.
- [ ] Vérifier les formules de PnL brut, commissions, slippage, funding, rendement net, equity réalisée/valorisée et drawdown ; rapprocher un échantillon de trades calculés à la main.
- [ ] Contrôler que les règles de marge, exposition, tailles de position et limites de capital sont appliquées comme annoncé. Un historique calculé avec un plafond de 5x ne prouve pas qu’un portefeuille plafonné à 1x aurait exécuté les mêmes trades.
- [ ] Vérifier que les observations utilisées pour choisir les paramètres ne sont pas présentées comme validation indépendante.

**Livrable :** revue d’intégrité avec tests ou références de code, écarts, hypothèses non reproduites et décision sur la confiance accordée aux résultats.

## G0.4 — Conditions de coût comparables

Hypothèses déjà documentées pour les campagnes principales : frais taker 0,05 % par exécution, glissement défavorable 0,025 % par exécution et financement historique modélisé. Elles doivent être vérifiées dans chaque campagne, pas présumées universelles.

- [ ] Confirmer que les deux variantes utilisent les mêmes hypothèses de commission à l’entrée et à la sortie.
- [ ] Confirmer que le slippage est appliqué au bon sens et à chaque exécution pertinente.
- [ ] Confirmer l’inclusion du funding réellement dû pendant la durée des positions, et pas seulement le taux présent au signal.
- [ ] Produire le scénario de coûts doublés de façon identique pour les deux variantes : frais doublés et slippage doublé.
- [ ] Examiner les sensibilités retard d’exécution et impact de marché séparément du scénario de coûts doublés ; ne pas additionner ou mélanger des stress différents sans le préciser.
- [ ] Quand les éléments existent, contrôler spread, liquidité/notionnel, gaps et écart entrée/sortie. Si l’impact de marché n’est pas simulé, l’écrire comme limite.
- [ ] Identifier le tarif réellement attendu pour le compte pilote ; ne pas considérer automatiquement le tarif de recherche comme le tarif réel garanti.
- [ ] Produire des résultats nets, jamais sélectionner sur le brut.

**Livrable :** tableau des coûts de base et des stress avec la même convention pour les deux candidats.

## G0.5 — Périodes, walk-forward et biais de sélection

- [ ] Identifier les segments de développement/sélection, validation et test final, avec dates exactes et nombre d’observations/trades.
- [ ] Démontrer que le segment présenté comme test final n’a pas servi à choisir entre paramètres après observation de ses résultats. Si cela n’est pas démontrable, le marquer « contaminé / pas indépendant ».
- [ ] Vérifier les rapports walk-forward : à chaque fenêtre, les choix de paramètres sont faits uniquement avec le passé, puis évalués sur la fenêtre suivante.
- [ ] Consigner le nombre de variantes, essais ou réglages déjà testés. La synthèse rappelle que les mêmes années ont été examinées de nombreuses fois : le biais de sélection doit donc faire partie de la décision.
- [ ] Si les preuves actuelles ne permettent pas une validation honnête, ne pas relancer arbitrairement tout l’historique ; exécuter uniquement les folds ou tests complémentaires nécessaires avec une procédure préenregistrée, puis préserver un segment final non consulté.
- [ ] Couvrir plusieurs régimes de marché et plusieurs années. Afficher les résultats par année, actif, sens long/short et régime quand les données le permettent.
- [ ] Calculer l’incertitude de l’espérance nette, idéalement par bootstrap en blocs ou méthode cohérente avec les séries temporelles ; une simple moyenne de trades ne suffit pas à prouver la stabilité.
- [ ] Établir le nombre de trades hors échantillon. Proposition de seuil de screening : au moins 100 trades OOS agrégés, répartis sur plusieurs périodes et actifs. En dessous, documenter le manque de puissance statistique et ne pas transformer une estimation fragile en PASS sans exception explicitement justifiée.
- [ ] Contrôler les résultats sans le meilleur actif et sans la meilleure année afin de détecter un résultat entièrement dépendant d’un seul contributeur.
- [ ] Si une seule période ou un seul actif porte l’essentiel du résultat, consigner le risque de concentration et décider selon un seuil défini avant le verdict.

**Livrable :** matrice par fenêtre, taille d’échantillon, résultats par sous-période, note de contamination éventuelle et mesure d’incertitude.

## G0.6 — Tableau de métriques obligatoire

Pour chaque candidat et chaque segment (historique complet, validation OOS/walk-forward, récent, coûts doublés, autres stress disponibles), produire au minimum :

- [ ] Capital final et rendement net en % ; CAGR seulement si calculé sur une durée et une convention correctes.
- [ ] PnL net, espérance nette en R par trade, nombre de trades, taux gagnant avec taille d’échantillon et intervalle d’incertitude.
- [ ] Profit factor net, gain/perte moyen, durée moyenne et médiane des positions, pire trade, série maximale de pertes.
- [ ] Maximum drawdown sur equity marquée (pas uniquement réalisée), durée de récupération et pertes par année/régime.
- [ ] Sharpe/Sortino ou autres ratios seulement si la fréquence, la définition et les hypothèses sont documentées ; inscrire « non calculé » plutôt que les inventer.
- [ ] Frais, slippage et funding séparés ainsi que leur part du résultat brut.
- [ ] Exposition brute maximale/moyenne, risque au stop, nombre de positions simultanées, concentration par actif et nombre de signaux refusés par limite.
- [ ] Nombre de signaux qui auraient été supprimés par le futur plafond 1x, le risque agrégé et les limites de capital ; ne pas confondre signal théorique et trade exécutable.
- [ ] Résultats stressés et explication des cas où les performances changent de classement.

**Livrable :** comparaison côte à côte 2/2 contre 1,5/1,5, avec données sources et calculs reproductibles.

## G0.7 — Règle de décision à geler avant de relire le classement

Les seuils ci-dessous sont une proposition prudente à approuver et figer avant le verdict final ; ils ne décrivent pas une performance déjà démontrée.

- [ ] Le candidat doit avoir une espérance nette OOS positive, après frais, slippage et funding.
- [ ] Proposition de seuil de robustesse : profit factor net OOS d’au moins 1,10 en scénario de base ; le stress de coûts doublés doit conserver une espérance nette non négative ou montrer clairement pourquoi le risque est jugé inacceptable. Les seuils approuvés ne doivent plus être modifiés après lecture des résultats.
- [ ] Préférer une borne basse de l’intervalle de confiance de l’espérance nette qui reste positive. Si l’intervalle inclut zéro, classer le résultat comme non suffisamment probant plutôt que présenter la rentabilité comme établie.
- [ ] Le drawdown doit être compatible avec les limites approuvées pour le pilote après test du sizing cible et du coupe-circuit ; le drawdown de l’historique actuel calculé avec un autre niveau de risque n’est pas directement transposable.
- [ ] Un rendement supérieur ne compense pas une violation de limite de risque, une détérioration extrême sous coûts doublés ou un échec OOS.
- [ ] Préférer la variante la plus robuste à paramètres et hypothèses identiques. Si aucune ne passe les critères, décider NO-GO ; ne pas choisir artificiellement « la moins mauvaise ».
- [ ] Si l’avantage ne tient pas après application du plafond de risque et d’exposition de G1, rouvrir la décision G0 ; ne pas conserver un PASS purement historique.

**Livrable :** règle de sélection datée, critères de risque approuvés, décision argumentée et approbation humaine explicite.

## G0.8 — Critères d’acceptation formels

### PASS uniquement si tous les points sont vrais

- [ ] Les preuves détaillées des deux variantes sont accessibles et ont été lues.
- [ ] Les hypothèses, paramètres, données et périodes sont comparables et reproductibles.
- [ ] L’intégrité temporelle, le financement, les frais et la comptabilité ont été contrôlés ; les limites restantes sont visibles.
- [ ] Une validation OOS/walk-forward défendable existe ; tout biais de sélection connu est consigné.
- [ ] Le tableau de métriques est complet ou chaque métrique indisponible est explicitement justifiée.
- [ ] Les critères de performance et de risque ont été figés avant le verdict et le candidat les satisfait.
- [ ] Les deux variantes ont été comparées sous les mêmes hypothèses de coûts et les scénarios de robustesse obligatoires.
- [ ] Le candidat retenu a un identifiant/version de stratégie, une configuration gelée et une justification de la décision.
- [ ] Le rapport explique si le résultat reste valable sous les limites de G1 ou quelles vérifications de sizing sont encore nécessaires avant de confirmer définitivement le choix.

### BLOCKED / NO-PASS si un point est vrai

- Rapport détaillé absent ou impossible à reproduire.
- Résultats non comparables, frais/funding manquants ou fuite temporelle non écartée.
- Aucune validation indépendante défendable.
- Critères de choix modifiés après lecture des résultats.
- Espérance nette OOS négative ou insuffisamment étayée ; robustesse insuffisante sous stress.
- Risque/drawdown non compatible avec la limite approuvée.
- Aucun candidat ne passe les critères.

### Artefacts à produire pour clôturer G0

- [ ] Manifeste des rapports et données.
- [ ] Rapport comparatif et tableau des métriques.
- [ ] Protocole OOS/walk-forward et résultats par segment.
- [ ] Liste des hypothèses et des limites, notamment biais de sélection.
- [ ] Décision G0 : PASS ou BLOCKED/NO-GO, variante retenue, commit, configuration, date et approbation.
- [ ] Mise à jour du tableau des gates dans la roadmap avec les liens vers les preuves.

---

# G1 — Sizing vérifiable du pilote à 500 €

## G1.1 — Prérequis d’entrée

- [ ] G0 a identifié un candidat, avec paramètres gelés et preuve de résultat net hors échantillon.
- [ ] Le capital maximal est confirmé à 500 € au total, sans réapprovisionnement automatique. Définir si les frais de conversion/transfert sont inclus dans cette enveloppe ; recommandation : oui.
- [ ] Le marché cible est confirmé : contrats perpétuels Binance USDⓈ-M en USDT, pas spot, pas portefeuille Demo et pas une autre plateforme.
- [ ] L’univers autorisé est gelé et correspond au test de G0 ; toute extension nécessite une décision explicite.
- [ ] Les garde-fous proposés dans la roadmap sont approuvés avant de coder ou de tester le résultat final.
- [ ] Les réglages de simulation courants sont préservés comme référence : ne pas modifier silencieusement le portefeuille papier en service et mélanger les trades calculés avec des règles différentes.
- [ ] Le test du sizing est réalisé dans un état papier/Demo indépendant, avec un identifiant et un fichier d’état propres.

## G1.2 — Enveloppe proposée à ratifier

| Contrôle | Proposition initiale | Règle d’implémentation attendue |
|---|---:|---|
| Capital réel total maximal | 500 € | Pas d’apport automatique ; convertir selon la valeur EUR/USDT au transfert réel |
| Risque planifié par entrée 4H | 0,50 % de l’equity courante | 2,50 € sur une equity de 500 €, avant tout effet de coûts si ceux-ci ne sont pas encore réservés |
| Risque planifié par renfort 1H | 0,25 % | 1,25 € sur 500 € |
| Risque initial cumulé ouvert | 1,50 % maximum | 7,50 € sur 500 €, toutes positions et ordres en attente confondus, tous actifs et les deux livres confondus |
| Stop de perte journalier | 2 % | 10 € sur 500 € au début de la journée de référence |
| Coupe-circuit total du pilote | -10 % du capital initial | -50 € à partir du capital initial, PnL latent/réalisé, commissions et funding inclus autant que possible |
| Exposition brute agrégée | 1,0 × equity disponible | Somme des notionnels absolus de toutes les positions et ordres d’entrée ouverts/réservés ; pas seulement l’exposition nette |
| Levier cible | 1x maximum | Vérifié côté échange ; aucune valeur de 5x héritée du Demo ne peut être présumée valide |
| Marge | Isolée si applicable et réellement disponible | Réglage vérifié côté échange, pas seulement un commentaire de configuration |
| Dépôt supplémentaire | Aucun | L’atteinte du coupe-circuit n’autorise pas à recharger le compte pour repartir |
| API | Trading uniquement, retraits interdits | Clé dédiée, secrets séparés du Demo et du réel, moindre privilège ; restriction IP lorsque possible |

Ces valeurs sont des propositions de conception, pas une configuration active ou une garantie de perte maximale. Un stop peut être exécuté avec du slippage ou un gap ; le coupe-circuit est une protection opérationnelle et non une garantie que la perte ne dépassera jamais son seuil.

## G1.3 — Calcul de taille d’ordre

- [ ] Définir l’equity de référence en USDT après conversion réelle et frais, le solde disponible, le PnL latent, les commissions et le funding. Ne pas utiliser un taux EUR/USDT fictif comme taux d’exécution.
- [ ] Calculer le budget de risque par position à partir de l’equity courante et de la règle 4H/1H, puis le limiter au budget restant sous le risque cumulé maximal.
- [ ] Définir l’écart exact entre prix d’entrée prévu et stop déclencheur arrondi, en tenant compte du sens LONG/SHORT.
- [ ] Réserver explicitement un coût par unité pour commissions entrée/sortie, slippage adverse et une hypothèse documentée de funding défavorable. Ne jamais compter un funding potentiellement reçu comme réduction garantie du risque.
- [ ] Calculer la quantité brute à partir du budget de risque divisé par le risque monétaire estimé par unité ; appliquer ensuite les limites de notionnel, equity disponible, exposition brute, marge, quantité maximale et autres plafonds.
- [ ] Arrondir la quantité vers le bas selon le pas de marché ; arrondir le stop de manière directionnelle sans augmenter le risque approuvé. Recalculer le risque après tous les arrondis.
- [ ] Calculer le notionnel après quantification, les commissions, la marge, le levier effectif et le risque total réel au stop arrondi.
- [ ] Refuser le trade si la quantité tombe sous le minimum de la plateforme, si les filtres sont inconnus/invalides, si le stop n’est pas valide ou si le minimum d’ordre impose de dépasser le budget. Ne jamais augmenter la taille uniquement pour atteindre le minimum.
- [ ] Après remplissage, relire la quantité réellement exécutée et le prix moyen réel, recalculer le risque, vérifier le stop réellement accepté et s’assurer que l’exposition et le risque cumulés restent dans les limites. Une anomalie déclenche la procédure de sécurité testée ; aucune position ne doit rester non protégée.
- [ ] Définir comment gérer les fills partiels, l’écart d’entrée trop important, le refus du stop, le timeout d’ordre et les états inconnus. Le comportement doit être déterministe et couvert par tests.
- [ ] Garantir que les positions LONG/SHORT, les renforts 1H, les positions 4H et les ordres en attente sont tous inclus dans les calculs agrégés, sans double comptage ni omission.
- [ ] Gérer les signaux simultanés de plusieurs actifs de façon séquentielle ou atomique pour qu’ils ne réservent pas tous le même budget disponible.
- [ ] Empêcher qu’un redémarrage du processus, une nouvelle version ou une publication de l’état réinitialise ou oublie le budget quotidien, le capital de départ, les positions ou un coupe-circuit déjà déclenché.

**Formule de contrôle conceptuelle :**

- Budget individuel = min(equity × taux de risque, risque restant autorisé).
- Quantité candidate = budget individuel / risque estimé par unité, coûts et stop arrondi inclus, puis arrondie vers le bas.
- Risque cumulé = somme du risque de toutes les positions et entrées en attente, coûts défavorables compris.
- Exposition brute = somme des valeurs absolues des notionnels de toutes les positions et entrées réservées.
- Ordre autorisé uniquement si toutes les limites restent satisfaites après arrondi et réservation des ordres en attente.

Le calcul exact doit être écrit dans la spécification technique et partagé par le replay, le contrôle d’ordre et les tests. Un calcul affiché sur le dashboard sans contrôle dans l’exécuteur n’est pas une protection.

## G1.4 — Filtres Binance et conditions de compte

À contrôler à partir de l’API officielle actuelle du compte/marché au moment du test, pas de valeurs codées en dur :

- [ ] Statut du symbole, actif de cotation/marge et type de contrat corrects.
- [ ] PRICE_FILTER / tick size du prix de stop.
- [ ] LOT_SIZE et MARKET_LOT_SIZE, quantité minimale/maximale et step size.
- [ ] Filtre de notionnel minimum applicable aux ordres concernés, ainsi que plafond de notionnel interne.
- [ ] Règles d’ordre conditionnel/stop, quantité reduce-only, prix déclencheur et éventuelles limites d’ordres ouverts.
- [ ] Mode de position attendu, cohérence entre One-way/Hedge et paramètres transmis. Si le mode réel ne correspond pas au mode supporté par l’exécuteur, aucune entrée.
- [ ] Levier réellement configuré et marge isolée si applicable ; la simple requête « changer levier » ne prouve pas le type de marge.
- [ ] Solde, marge disponible, marge initiale, marge de maintenance, prix de liquidation et notionnels calculés ; toute valeur absente ou divergente doit faire échouer le contrôle d’entrée.
- [ ] Pas de mélange de clés, endpoints, états ou ordres entre Demo et réel. Les clés ne sont jamais stockées dans Git ni incluses dans les rapports.
- [ ] Liste blanche des symboles et refus par défaut d’un symbole nouveau, suspendu ou dont les règles sont inconnues.

Référence API pour les règles et filtres de marché : [Binance USDⓈ-M Futures — Exchange Information](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Exchange-Information). Les règles de marché doivent être relues au moment de l’exécution car elles peuvent évoluer.

## G1.5 — Limites et comportement des coupe-circuits

- [ ] Définir l’equity de début de journée et le fuseau/instant de remise à zéro ; calculer le PnL journalier avec PnL latent et réalisé, commissions et funding, sans attendre la clôture du trade.
- [ ] À -2 % journalier : refuser les nouvelles entrées, garder les protections existantes actives, publier une alerte et exiger une condition de reprise explicite. La décision de clôture forcée quotidienne doit être tranchée et documentée avant le réel ; elle ne doit pas être laissée implicite.
- [ ] À -10 % global du capital initial : verrouiller durablement les nouvelles entrées, fermer les positions selon une procédure testée, contrôler l’absence de position résiduelle et ne reprendre qu’après revue et réarmement humains explicites.
- [ ] Les limites doivent être calculées sur la valeur réelle du compte et non sur la seule equity du portefeuille papier.
- [ ] Persister le drapeau de coupe-circuit hors de la mémoire du processus ; un redémarrage, un échec CI/CD, une publication de JSON ou un nouveau déploiement ne doit pas le réinitialiser.
- [ ] Si le prix, le funding, le solde ou l’état de position est périmé, invalide ou non rapproché, ne pas ouvrir de position.
- [ ] Si le stop accepté n’est pas visible/confirmé après l’entrée, arrêter les nouvelles entrées et appliquer la procédure de fermeture de secours testée.
- [ ] Définir l’alerte, le canal de notification, le responsable, le délai de contrôle et la trace d’audit pour chaque déclenchement.

## G1.6 — Validation du sizing sur données et tests

- [ ] Produire une feuille/table de sizing reproductible pour chaque actif autorisé, LONG et SHORT, avec prix indicatif, ATR, entrée, stop brut/arrondi, écart de stop, budget de risque, frais, slippage/funding stress, quantité brute/arrondie, notionnel, marge, levier, risque net estimé et décision prise/ignorée.
- [ ] Couvrir des stops serrés et larges, différents prix/ATR et la proximité de limites de minimum d’ordre.
- [ ] Tester explicitement l’arrondi de stop des deux côtés ; une quantité ou un stop arrondi ne doit jamais augmenter silencieusement le risque au-delà de la limite.
- [ ] Tester les cas de deux ou plusieurs signaux simultanés, positions existantes, renfort 1H et exposition déjà proche de 1x.
- [ ] Tester le plafond agrégé de risque avec positions dans le même sens, sens opposés et actifs corrélés ; le plafond s’applique au total, pas séparément à chaque actif.
- [ ] Tester la limite d’exposition brute avec ordres d’entrée en attente inclus.
- [ ] Tester que les trades dont le minimum Binance dépasse le risque/notionnel autorisé sont ignorés et tracés, sans contournement du plafond.
- [ ] Tester frais d’entrée/sortie, slippage défavorable et réserves de funding ; absence d’une donnée de coût requise mène à un rejet ou à une hypothèse conservatrice explicitement codée.
- [ ] Tester le daily stop, le coupe-circuit total, la persistance des verrous et leur non-réinitialisation au redémarrage.
- [ ] Tester remplissage partiel, écart d’exécution défavorable, timeout, ordre dupliqué, stop rejeté, position non rapprochée, filtre API invalide et données de marché périmées.
- [ ] Lancer les tests unitaires et d’intégration sur le commit candidat, avec preuves de résultats. Le statut global vert ne suffit pas si un job critique est configuré pour ignorer son échec.
- [ ] Faire tourner le moteur de replay avec les règles de sizing du pilote : plafonds de risque, exposition 1x, gestion des ordres refusés et coupe-circuit. Comparer à l’ancienne baseline et compter les signaux devenus inexécutables.
- [ ] Si les nouvelles limites modifient sensiblement l’ensemble des trades, le résultat net ou le drawdown, rouvrir G0 et refaire la décision ; ne pas extrapoler linéairement les résultats historiques.
- [ ] Conserver le portefeuille papier historique comme référence et créer un état dédié au sizing pilote. Ne pas écraser les résultats d’une configuration différente.

## G1.7 — Écarts d’implémentation visibles à traiter ou à affecter à une gate suivante

Les points suivants sont des écarts observés dans la version examinée ou des contrôles qui restent à démontrer. Ils ne sont pas marqués comme corrigés.

- [ ] Remplacer, pour le candidat de pilote, le simple principe « quantité papier × scale » par un sizing vérifié contre budget de risque, stop arrondi, frais, funding adverse, exposition totale et marge disponible.
- [ ] Implémenter et tester les plafonds agrégés (risque ouvert maximum 1,5 %, exposition brute maximum 1x, perte journalière, coupe-circuit total) côté exécuteur et dans le replay ; un plafond par ordre ne suffit pas.
- [ ] Distinguer et isoler la configuration de recherche, le portefeuille papier courant, le miroir Demo et le futur pilote réel. La configuration actuelle à 2 % / 1 %, scale 1 et levier 5 ne constitue pas le profil pilote approuvé.
- [ ] Vérifier dans le code de l’exécuteur la cohérence entre la quantité demandée et la quantité réellement exécutée lorsqu’un fill est partiel ; le stop doit protéger exactement la position restante, pas une quantité théorique différente.
- [ ] Vérifier et corriger si nécessaire l’arrondi directionnel du stop : l’arrondi actuel observé utilise ROUND_DOWN sans distinction de sens pour le prix de déclenchement ; démontrer par tests que l’arrondi n’augmente pas le risque ni ne crée un stop invalide.
- [ ] Recalculer le risque sur le prix d’entrée réel, la quantité réellement exécutée et le stop accepté/arrondi, pas seulement à partir du prix et du risque par unité simulés.
- [ ] Le PnL réel net doit finalement intégrer le funding ; le code audité pour rReal utilise prix, quantités et commissions sans déduction explicite du funding. Affectation principale à G4, mais la validation du budget de risque ne doit pas ignorer cette dépendance.
- [ ] La configuration Demo expose un levier de 5 et le job de copie Demo tolère certains échecs. Affectation principale à G2/G3/G5 ; ce comportement ne doit pas être réutilisé comme preuve de sécurité du pilote réel.
- [ ] Confirmer et tester le type de marge configuré côté compte. La présence d’un réglage de levier ne prouve pas que le compte est en marge isolée.
- [ ] Ne pas modifier le fichier de configuration papier actif ni redéployer le job d’exécution réel avant une décision et une revue distinctes. Les changements G1 doivent être versionnés dans une configuration/état de pilote séparés.

## G1.8 — Critères d’acceptation formels

### PASS uniquement si tous les points sont vrais

- [ ] Candidat G0, configuration, commit et paramètres exacts sont référencés.
- [ ] Les valeurs de risque, d’exposition, de pertes journalières et de coupe-circuit sont approuvées et définies sans ambiguïté.
- [ ] La conversion des 500 € en USDT est faite avec un taux réel au moment du financement, les frais inclus dans l’enveloppe.
- [ ] Le sizing est reproductible et vérifié pour tous les actifs, les deux sens et les cas limites.
- [ ] Chaque ordre respecte les limites après arrondis, frais réservés, vérification des filtres d’échange, compte tenu des positions et ordres déjà ouverts.
- [ ] Aucun signal n’est forcé au-dessus du risque autorisé pour satisfaire un minimum de quantité/notionnel.
- [ ] L’exposition brute, le risque cumulé et le budget disponible sont contrôlés au niveau du portefeuille complet, toutes stratégies/timeframes confondues.
- [ ] Les limites journalières et globales sont calculées sur l’equity réelle, persistantes et testées au redémarrage.
- [ ] Les résultats sont reproductibles par replay avec le sizing final et la stratégie conserve un profil net/risque compatible avec les règles G0 ; toute dégradation importante retourne à G0.
- [ ] Les tests couvrent les conditions normales, arrondis, filtres, limites, erreurs d’API, états inconnus et protection du stop.
- [ ] Les changements sont isolés du portefeuille papier courant et aucun ordre réel n’a été envoyé pendant la validation.
- [ ] Les preuves, les liens des runs de tests, la configuration, les limites et le statut sont enregistrés dans la roadmap.

### BLOCKED si un point est vrai

- Taille ou exposition calculée uniquement à partir d’un facteur fixe non validé.
- Risque agrégé, exposition agrégée ou coupe-circuit non appliqué à l’exécuteur.
- Minimum de marché obligeant à dépasser le budget de risque.
- Stop arrondi/accepté ou quantité remplie non validée.
- Écart non réconcilié entre le compte, les positions, les ordres et l’état local.
- Limite journalière ou coupe-circuit perdu au redémarrage.
- Les limites de G1 changent substantiellement les résultats sans revalidation G0.
- Tests ou preuves critiques manquants.

### Artefacts à produire pour clôturer G1

- [ ] Spécification de sizing, formule exacte et règles de rejet.
- [ ] Configuration de pilote indépendante, désactivée par défaut, sans credentials ni possibilité d’envoyer des ordres réels pendant cette gate.
- [ ] Tableau de sizing par symbole/scénario et rapport de limites respectées.
- [ ] Tests unitaires et d’intégration, dont les cas de seuil et de redémarrage.
- [ ] Rapport replay sous le sizing et les coupe-circuits proposés.
- [ ] Décision G1 : PASS ou BLOCKED, avec commit, configuration, preuves et propriétaire des blocages restants.
- [ ] Roadmap mise à jour ; aucune gate ultérieure n’est considérée validée par la seule réussite de G1.

---

# Ordre d’exécution recommandé

1. **G0-A — Rassembler les preuves existantes** : récupérer les rapports locaux des deux variantes et produire un manifeste avec leurs chemins/empreintes.
2. **G0-B — Auditer l’équité et l’OOS** : confirmer que les tests n’utilisent pas d’information future et que les périodes annoncées OOS sont réellement indépendantes de la sélection.
3. **G0-C — Figer les critères** : approuver par écrit les seuils statistiques, les stress et les limites de risque avant de relire le classement final.
4. **G0-D — Comparer et décider** : rapport comparatif signé et PASS ou BLOCKED ; ne pas choisir la moins mauvaise si aucune ne passe.
5. **G1-A — Ratifier l’enveloppe** : 500 €, conversion, risque individuel/cumulé, exposition brute, levier, perte quotidienne et coupe-circuit global.
6. **G1-B — Concevoir le sizing** : formule après arrondis, frais, slippage et financement défavorable ; filtres actuels de la plateforme.
7. **G1-C — Implémenter dans une voie pilote isolée** : garder les livres papier actuels et Demo distincts ; aucune clé réelle ni ordre réel.
8. **G1-D — Tester les limites et les erreurs** : cas limites, filtres, stops, fills partiels, budget agrégé, coupe-circuits et redémarrage.
9. **G1-E — Rejouer le candidat sous les limites** : mesurer les trades rejetés, le résultat net, le drawdown et la robustesse ; si l’avantage n’est plus suffisant, rouvrir G0.
10. **G1-F — Enregistrer la preuve et décider** : PASS seulement si chaque critère est prouvé ; sinon BLOCKED avec le blocage précis, l’action, le responsable et la preuve attendue.

**Règle de sécurité finale :** G0 et G1 n’autorisent aucun ordre réel. Une gate se passe avec des preuves, pas avec une date, un dashboard vert ou une estimation de gain historique.
