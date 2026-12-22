# TR_opti — Spécification de stratégie actions US : momentum relatif intraday

**Statut :** hypothèse à tester, non implémentée, non backtestée, rentabilité inconnue.  
**Marché :** actions ordinaires liquides cotées au NYSE/Nasdaq, compte-titres (pas PEA).  
**Style :** intraday, long-only, aucune position conservée après la séance.  
**Rôle :** candidate distincte de l'Opening Range Breakout (ORB) décrite dans `docs/STRATEGIE-ACTIONS-ORB-SPEC.md`. Cette stratégie classe la force relative d'actions par rapport au marché ; elle ne déclenche pas une entrée sur cassure du plus haut de l'opening range.

## 1. Hypothèse à falsifier

Au cours de certaines séances, les actions affichant une surperformance nette et suffisamment large par rapport au marché pendant les 30 premières minutes peuvent continuer à surperformer pendant le reste de la séance. L'hypothèse est que cette persistance intraday peut compenser les coûts de transaction lorsque l'on sélectionne uniquement des actions liquides et que l'on limite les entrées.

Ce n'est pas une affirmation de rentabilité. Le signal peut être expliqué par l'ouverture, les annonces, le secteur, ou disparaître après frais. Il faut tester la robustesse par période, secteur, volatilité et coûts.

## 2. Données et univers

- Barres OHLCV de 5 minutes horodatées en heure de New York, avec timestamps et calendrier de marché fiables.
- Référence de marché : SPY, aligné sur les mêmes barres.
- Univers point-in-time d'actions ordinaires NYSE/Nasdaq ; exclure ETF, ADR si les données ne permettent pas un traitement cohérent, preferred shares, penny stocks et instruments à effet de levier.
- Filtrage à chaque date avec uniquement l'information disponible à cette date : prix de clôture précédent >= 10 USD, médiane du dollar-volume quotidien sur les 20 séances précédentes >= 20 M USD, et historique suffisant pour calculer les indicateurs.
- Ne pas reconstruire l'univers historique à partir des seuls tickers encore cotés. Inclure les titres radiés quand les données sont disponibles ; traiter splits, dividendes et symbol changes.
- Pas de décision avant la clôture de la barre de 09:55–10:00 ET. Ne pas utiliser des données futures ni une barre non terminée.

Si les données point-in-time ou les actions radiées sont indisponibles, documenter explicitement ce biais et ne pas présenter le test comme une validation définitive.

## 3. Signal quotidien déterministe

Pour chaque séance régulière américaine :

1. Calculer le rendement de l'action entre la clôture précédente ajustée des corporate actions et le close de la barre de 09:55–10:00 ET. Calculer de la même façon le rendement de SPY.
2. Calculer la surperformance absolue relative : `excess_return = stock_return_0930_1000 - SPY_return_0930_1000`.
3. L'action est admissible uniquement si :
   - rendement action 09:30–10:00 >= +1,0 % ;
   - surperformance par rapport à SPY >= +0,5 point de pourcentage ;
   - close de la barre 09:55–10:00 est supérieur au VWAP calculé depuis 09:30 ;
   - volume cumulé 09:30–10:00 >= 1,2 fois la médiane du volume cumulé sur le même intervalle des 20 séances précédentes, à condition que ces données de profil intraday soient disponibles ;
   - aucune donnée invalide, barre manquante ou suspension de cotation non gérée.
4. Classer les actions admissibles par `excess_return` décroissant. Sélectionner au maximum les 3 premières, avec un maximum de 1 action par secteur GICS si le mapping sectoriel point-in-time est disponible. Si aucune action ne passe, ne pas trader ce jour-là.
5. Les seuils ci-dessus sont des paramètres initiaux pré-enregistrés pour le test, pas des valeurs optimisées ni des seuils prétendument optimaux.

## 4. Entrée et exécution

- Signal connu après clôture de la barre 09:55–10:00 ET.
- Entrée simulée au prix d'ouverture de la barre suivante (10:00–10:05 ET), avec spread et slippage modélisés. Si ce prix ou les données d'exécution ne sont pas disponibles, ne pas remplacer silencieusement par le close du signal.
- Une seule entrée par titre et par séance.
- Pas d'ajout à une position perdante, pas de pyramiding, pas de short, pas de levier ajouté.
- En simulation réaliste, appliquer les tailles de lots, la liquidité disponible et un plafond de participation au volume de la barre (par défaut <= 1 % du volume de barre, à tester selon le capital).

## 5. Stop, cible, sizing et sortie

- Calculer ATR(14) sur les barres 5 min complètes disponibles jusqu'à 10:00 ET ; aucun accès à la barre future.
- Stop initial : entrée - 1,0 × ATR(14) 5 min.
- Cible initiale : entrée + 1,5 × distance de risque initiale.
- Sortie au premier événement observable entre stop, cible et sortie temporelle.
- Sortie temporelle au prix d'ouverture de la barre 15:45–15:50 ET, avec coûts de sortie ; si stop et cible sont tous deux touchés dans une même barre de 5 min et que l'ordre intrabar est inconnu, utiliser l'hypothèse conservatrice (stop d'abord) ou des données plus fines. Fermer toute position avant la clôture régulière, sans overnight.
- Risque planifié par position : 0,25 % de l'equity au début de la séance, calculé selon la distance au stop et ajusté pour les frais prévisibles. Risque agrégé initial maximum : 0,75 % de l'equity pour 3 positions.
- Arrêter les nouvelles entrées si le P&L net réalisé de la séance atteint -1,0 % de l'equity de début de séance. Ce garde-fou ne remplace pas le contrôle des gaps, des suspensions ou des exécutions au-delà du stop.

## 6. Coûts obligatoires

Le moteur doit déduire, par ordre et par côté :
- commissions et minimums du courtier, avec modèle configurable et source/date de la grille tarifaire ;
- spread bid-ask, idéalement observé ; sinon proxy documenté et test de sensibilité ;
- slippage selon la volatilité, la taille et la liquidité, pas une exécution systématique au mid ;
- frais de données et coût de conversion EUR/USD si le capital est suivi en EUR ;
- coûts réglementaires ou de marché applicables à la transaction, si pertinents ;
- coût des ordres non exécutés et gaps au-delà du stop dans les tests de stress.

Rapporter les résultats bruts et nets. Faire un scénario central, un scénario de coûts ×2 et un scénario pessimiste de spread/slippage. Ne pas réutiliser automatiquement les hypothèses de frais crypto.

## 7. Protocole de validation

- Données visées : au moins 7 ans de barres 5 min si disponibles, incluant périodes de hausse, baisse et forte volatilité.
- Séparation chronologique : 60 % développement, 20 % validation, 20 % test final scellé ; puis walk-forward par fenêtres temporelles, par exemple 3 mois hors échantillon après une fenêtre d'apprentissage fixe.
- Les seuils de départ sont gelés pour le premier test. Si des paramètres sont optimisés, faire la sélection uniquement dans l'échantillon d'apprentissage, enregistrer tous les essais et conserver un test final jamais utilisé pour sélectionner.
- Comparaisons :
  1. stratégie principale nette de tous les coûts ;
  2. même signal sans filtre SPY relatif ;
  3. même signal sans filtre VWAP ;
  4. mêmes entrées avec sortie temporelle seule ;
  5. achat de SPY sur le même horizon temporel comme contexte de marché, sans le présenter comme une comparaison parfaitement équivalente à une stratégie intraday ;
  6. ORB de `docs/STRATEGIE-ACTIONS-ORB-SPEC.md` sur exactement les mêmes périodes, univers et hypothèses de coûts.
- Rapport : nombre de trades et de séances, expectancy nette en R et en USD, profit factor, taux de réussite et intervalle d'incertitude, Sharpe/Sortino, drawdown maximal, rendement net, turnover, temps en position, coût moyen/trade, stabilité par année, secteur, ticker, quartile de liquidité et régime SPY.
- Vérifier les résultats avec bootstrap par blocs de séances ou méthode équivalente qui préserve la dépendance temporelle. Rapporter l'incertitude et le nombre d'essais effectués.

## 8. Critères pré-enregistrés de décision

Ces critères sont des seuils de recherche proposés, non des garanties :

**Poursuivre les recherches seulement si** :
- expectancy nette hors échantillon > 0 ;
- profit factor hors échantillon >= 1,10 ;
- au moins 300 trades hors échantillon et 100 séances, si les données permettent ce volume ;
- au moins 60 % des fenêtres walk-forward sont positives après coûts ;
- aucun trimestre ne représente à lui seul plus de 50 % du profit total hors échantillon ;
- la stratégie reste non catastrophique avec coûts ×2 et n'est pas dépendante d'un ou deux tickers ;
- le drawdown, la concentration et le risque de queue sont acceptables selon une limite fixée avant d'examiner les résultats.

**Rejeter ou redéfinir si** :
- expectancy <= 0 après frais ;
- le résultat disparaît avec une légère hausse des coûts ;
- les profits sont concentrés dans une période, un secteur ou quelques titres ;
- la performance dépend d'un biais de survivance, d'un timestamp incorrect, d'un look-ahead ou d'une hypothèse de fill irréaliste ;
- le nombre d'observations est insuffisant pour conclure.

Un passage des critères signifie uniquement « candidat à une recherche plus poussée », jamais « prêt pour l'argent réel ». Étape suivante éventuelle : paper trading sans ordre réel, puis réévaluation indépendante.

## 9. Architecture d'implémentation indicative

Réconcilier d'abord avec l'architecture réelle de TR_opti avant de créer des fichiers. Séparer au minimum :
- univers point-in-time et calendrier de marché ;
- fournisseur de données OHLCV + qualité et corporate actions ;
- calcul du rendement relatif, VWAP et profil de volume intraday ;
- sélection cross-sectionnelle à 10:00 ET ;
- moteur de sizing, ordres, stops/cibles et sortie temporelle ;
- modèle de frais et slippage propre aux actions ;
- backtest sans look-ahead, rapports et tests d'ablation ;
- adaptateur broker séparé, simulation/paper uniquement tant que les résultats ne sont pas validés.

Tests unitaires indispensables : changement d'heure, jours fériés/demi-séances, barre manquante, action suspendue, split, données point-in-time, timestamp de clôture du signal, entrée à la barre suivante, stop et cible touchés dans la même barre, coût par côté, sortie avant clôture, limite de perte journalière, absence de position overnight.

## 10. Checklist d'acceptation technique

- [ ] Les signaux utilisent uniquement des données disponibles après 10:00 ET.
- [ ] Le classement est reproductible et indépendant de l'ordre des lignes.
- [ ] L'univers historique ne souffre pas de survivorship bias non documenté.
- [ ] Les fills utilisent des prix disponibles après le signal et intègrent les coûts.
- [ ] Stops, cibles et limites de risque sont testés.
- [ ] Les résultats bruts et nets, y compris les scénarios de stress, sont exportés.
- [ ] Le test final hors échantillon n'a pas servi au réglage des paramètres.
- [ ] Aucune connexion d'exécution réelle ni aucun ordre réel n'est activé par ce module.

**Avertissement :** ce document est une spécification de recherche, pas un conseil financier ni une affirmation de rentabilité. Aucun code n'a été exécuté et aucun backtest n'a été réalisé par la création de cette spécification.
