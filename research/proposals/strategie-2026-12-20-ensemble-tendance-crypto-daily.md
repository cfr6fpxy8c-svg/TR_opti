# Candidate du 20 décembre 2026 — Ensemble de tendance crypto multi-horizons

**Statut :** proposée — nouveauté à vérifier, non testée  
**Objectif :** étudier si une stratégie peut faire croître un capital initial de 500 € à long terme, sans dépasser le risque de la référence TR_opti définie avant le test. Aucun résultat n'est garanti.

## Hypothèse

Les tendances persistantes des cryptoactifs pourraient être captées par des cassures sur plusieurs horizons, avec une allocation ajustée à la volatilité. L'ensemble de fenêtres peut réduire la dépendance à un seul horizon, mais peut aussi surajuster les données et échouer dans les marchés latéraux.

## Règles proposées pour le test initial

- **Marché :** crypto spot, sans levier.
- **Unité de temps :** bougies quotidiennes UTC. Signal calculé après clôture, exécution simulée au prochain prix disponible.
- **Univers :** actifs liquides sélectionnés selon des règles préenregistrées, avec l'univers historique connu à chaque date et les actifs délistés si les données sont disponibles.
- **Entrée longue :** clôture supérieure au plus haut des clôtures précédentes sur une fenêtre parmi 20, 40, 60, 90, 120, 150, 200, 250 ou 360 jours.
- **Sortie :** stop suiveur fondé sur le milieu du canal haut/bas associé à la fenêtre d'entrée ; pour une position longue, le stop ne baisse jamais.
- **Allocation :** dimensionnement inversement proportionnel à la volatilité réalisée sur 90 jours, cible de volatilité initiale de 20 %, exposition totale plafonnée à 100 % du capital. La normalisation, le rééquilibrage et le traitement des signaux simultanés doivent être définis avant le test.
- **Références :** buy-and-hold BTC sur les mêmes dates et stratégie TR_opti comparable, seulement si les périodes et conventions de calcul sont identiques.

Ces paramètres sont des hypothèses de départ, pas une configuration optimale démontrée.

## Nouveauté par rapport à TR_opti

La synthèse publique évoque déjà des essais de tendance crypto multi-actifs, cassures/rotations, stops ATR et gestion de volatilité. Cette candidate est proche de familles déjà explorées ; sa nouveauté n'est donc pas établie. Le registre détaillé `research/knowledge/REGISTRE.md` et les fichiers de recherche locaux ne sont pas présents dans la version publique consultée. Il faut les consulter avant de conclure que la combinaison est nouvelle.

## Données et coûts

- Vérifier la disponibilité quotidienne sur sept ans, les trous de données, changements de symboles, dates de cotation/délistage, volumes et qualité de l'univers historique.
- Tester des hypothèses de coûts par exécution de 0,10 %, 0,25 % et 0,50 %, puis doubler les coûts ; intégrer spread, slippage dépendant de la liquidité, retard d'exécution et conversion en euros.
- Aucun coût de financement futures dans le scénario spot sans levier. Interdire toute fuite d'information future dans la sélection des actifs.

## Protocole de validation

1. Vérifier les données et le moteur avant la campagne.
2. Pré-enregistrer les règles, les coûts, les références et les critères de rejet.
3. Séparer chronologiquement développement, validation et période hors-échantillon ; effectuer un walk-forward.
4. Rapporter capital final, rendement net, drawdown maximal et durée de récupération, volatilité, turnover, frais, concentration des gains, nombre de trades et résultats par année/régime.
5. Tester coûts doublés, retard d'exécution, fenêtres voisines et ablation du dimensionnement par volatilité.
6. Comparer aux références sur des périodes et conventions identiques.
7. Rejeter si la performance dépend de quelques actifs/trades, s'effondre sous coûts stressés, ou si le drawdown hors-échantillon dépasse la référence de risque préalablement fixée.

## Risques et limites

Sur-optimisation due au nombre de fenêtres, biais de survivance des cryptoactifs, frais/slippage sous-estimés, changements de régime, concentration et risque de perte importante. Les drawdowns élevés observés dans certaines simulations historiques de TR_opti ne doivent pas être automatiquement acceptés comme budget de risque.

## Sources et vérifications à faire

- Dépôt : https://github.com/cfr6fpxy8c-svg/TR_opti
- Synthèse : https://github.com/cfr6fpxy8c-svg/TR_opti/blob/main/docs/SYNTHESE-RECHERCHE.md
- Piste externe à vérifier indépendamment : CXO Advisory, « Crypto asset trend-following strategies » : https://www.cxoadvisory.com/technical-trading/crypto-asset-trend-following-strategies/
- Avant toute recommandation de plateforme, vérifier l'entité et les services concernés dans les registres officiels AMF/Regafi/ESMA applicables aux résidents français.

## Décision actuelle

**À étudier sur sept ans après vérification du registre détaillé, des données et du moteur.** Aucun backtest n'a été exécuté pour cette candidate. Cette fiche n'autorise aucun changement de code ou de stratégie active, aucune action sur Binance Demo et aucun ordre réel.
