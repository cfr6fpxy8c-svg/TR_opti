# Recherche Polairyx — pistes de stratégies non testées (28 décembre 2026)

## Conclusion rapide

Polairyx peut apporter des hypothèses pour TR_opti, mais ce n'est pas principalement une boutique qui publie des règles algorithmiques complètes prêtes à reproduire. Le produit public est un terminal d'analyse macro : événements économiques et actualités, facteurs macro, régime de risque, positionnement COT, saisonnalité, corrélations, anticipations de taux et scénarios. Il présente aussi des biais directionnels par actif et, dans l'offre Pro, des signaux avec prix courant et résultats passés.

Les registres publiés dans TR_opti ne mentionnent pas encore de stratégie fondée sur une surprise macroéconomique horodatée ou sur les extrêmes COT. Ce sont donc des **candidats nouveaux au regard des registres consultés**, pas la preuve qu'ils n'ont jamais été testés dans une recherche locale non publiée.

Sources officielles consultées :
- [Accueil Polairyx](https://polairyx.com/)
- [Régime de marché](https://polairyx.com/features/regime-de-marche)
- [Pilote macro / drivers](https://polairyx.com/features/pilote-macro)
- [Positionnement COT](https://polairyx.com/features/cot)
- [Connecteur IA et limites des résultats](https://polairyx.com/connecteur-ia)
- [Conditions de vente](https://polairyx.com/cgv)

## Ce que Polairyx peut réellement apporter

1. **Surprises macro et événements** : mettre en relation les chiffres publiés et les attentes du marché (par exemple CPI, emploi, décisions de banque centrale) avec le prix et les actifs sensibles.
2. **Régime de marché** : contexte risk-on/risk-off, inflation, liquidité et volatilité, avec une lecture de leurs implications par actif.
3. **Positionnement COT** : repérer les situations de positionnement extrême des opérateurs à partir des rapports hebdomadaires de futures, puis chercher une confirmation de prix.
4. **Relations inter-marchés** : corrélations, dollar, taux et autres facteurs macro comme variables explicatives ou filtres, plutôt que comme signaux d'entrée autonomes.
5. **Saisonnalité et scénarios historiques** : variables de contexte à mesurer, pas prédicteurs suffisamment justifiés en eux-mêmes.

Polairyx annonce une couverture de neuf marchés majeurs (indices, matières premières, principales paires FX et principales cryptomonnaies). Cela **ne correspond pas à une couverture directe de toutes les actions individuelles NYSE/Nasdaq** ; son apport aux actions serait surtout un filtre de marché pour des univers tels que SPY/QQQ ou pour une stratégie individuelle déjà spécifiée.

## Candidats à garder au registre

### POL-01 — Surprise CPI + confirmation prix/taux (priorité de recherche)

**Hypothèse** : l'écart entre le CPI publié et le consensus n'est exploitable que lorsque la réaction de prix et celle des rendements souverains confirment la même direction. Le biais macro seul ne déclenche pas d'ordre.

- Univers initial : QQQ ou SPY comme proxy actions US ; BTC/USDT dans une analyse séparée, jamais agrégée aux résultats actions.
- Horizon : 15 minutes pour l'entrée ; un événement ne peut produire qu'une entrée.
- Préparation : enregistrer l'heure exacte de publication, la donnée réelle, le consensus connu avant publication et les révisions éventuelles. Définir à l'avance le signe « risk-on/risk-off » ; ne pas coder tous les événements comme si leur interprétation était identique.
- Règle exploratoire : attendre la clôture de la première bougie de 15 minutes post-publication. Pour un CPI inférieur au consensus, ne considérer un long que si les rendements courts baissent et que le prix casse le haut du range de réaction ; symétriquement, CPI supérieur, rendements en hausse et cassure baissière pour un short. Si les confirmations divergent, pas d'entrée.
- Garde-fous à figer avant les données : stop initial 1,5 ATR(14) sur 15 min, sortie à 2R ou après huit bougies, pas de réentrée pour le même événement. Ces valeurs sont des paramètres proposés pour le protocole, pas des valeurs optimales.
- Témoins : même règle de prix sans filtre macro, et comparaison des résultats quand les confirmations macro/prix divergent.
- Critères : P&L net, espérance nette en R, profit factor, drawdown, nombre d'événements/trades, performance par type d'événement et année ; coûts, spread et slippage majorés ; validation chronologique hors échantillon.

**Risque méthodologique** : les événements CPI sont peu nombreux et les chocs peuvent provoquer des spreads et des exécutions défavorables. Les résultats d'indices et de crypto doivent rester séparés. La règle ne doit pas être optimisée après observation de tous les résultats.

### POL-02 — Extrêmes COT + confirmation de retournement

**Hypothèse** : un positionnement spéculatif proche d'un extrême historique augmente le risque d'un retournement, mais ne doit pas être un signal de vente/achat seul.

- Univers envisageable : futures Nasdaq ou matières premières couvertes par les rapports CFTC ; éventuellement futures CME BTC comme proxy de positionnement institutionnel, sans prétendre représenter l'ensemble du marché crypto.
- Fréquence : données COT hebdomadaires, stratégie swing daily.
- Règle à formaliser : calculer le percentile du positionnement net spéculatif sur les 156 dernières observations publiées ; ne considérer une position qu'au-delà du 95e percentile ou en dessous du 5e, puis attendre une confirmation de prix définie à l'avance (par exemple cassure d'un canal daily de 20 séances dans le sens du retournement). Stop et sortie à préenregistrer.
- Point de sécurité des données : n'utiliser le rapport qu'après son heure de publication réelle, jamais à la date d'observation du positionnement si celle-ci est antérieure. Le rapport COT publié ne décrit pas nécessairement le positionnement spot ni tous les participants.
- Témoins : signal COT seul (diagnostic seulement), prix seul et COT + confirmation de prix.
- Critères : mêmes métriques nettes et hors échantillon que POL-01, plus comparaison par actif et catégorie de participants.

### POL-03 — Filtre de régime macro pour les stratégies techniques existantes

**Hypothèse** : le même breakout ne se comporte pas de façon identique dans un régime risk-on et risk-off. Ajouter une variable de régime inter-marchés pourrait éviter certaines entrées contre le contexte dominant.

- D'abord un **test d'ablation du filtre**, pas une nouvelle stratégie autonome : entrée/sortie identiques, puis comparaison sans filtre, avec filtre et éventuellement réduction de risque prédéfinie.
- Pour la crypto, le biais BTC EMA et les règles de volume déjà présents doivent rester le témoin ; le filtre macro ne doit pas être confondu avec une autre variante d'EMA.
- Pour les actions US, mesurer d'abord l'effet au niveau du marché (SPY/QQQ) avant de le transférer à des titres individuels.
- Ne pas reconstruire a posteriori le régime avec une analyse Polairyx actuelle : les valeurs historiques doivent être disponibles à l'instant de décision et horodatées.

## Limites de Polairyx et décision commerciale

La page du connecteur Polairyx précise que les résultats des signaux sont **bruts**, hors frais, spread et slippage ; elle indique aussi que saisonnalité et corrélations décrivent le passé avec une taille d'échantillon et ne sont pas des prévisions. Les pages publiques ne suffisent donc pas à valider un avantage net.

Selon ses conditions de vente consultées le 28/12/2026, l'essai dure sept jours, nécessite une carte et bascule en abonnement payant si l'utilisateur n'annule pas avant la fin ; les prix affichés pour la zone euro sont de 49,90 €/mois (Basic) et 99,90 €/mois (Pro). L'offre Pro donne accès aux signaux et à leurs résultats passés, mais on doit vérifier s'ils disposent d'un export historique point-in-time réutilisable avant de payer. Ne pas s'abonner uniquement pour des captures de biais actuels.

## Décision pour TR_opti

- Garder POL-01 comme **première piste à formaliser** si les données historiques point-in-time sont disponibles.
- Conserver POL-02 et POL-03 dans la file de recherche, sans les confondre avec des stratégies validées.
- Aucun backtest n'a été exécuté dans le cadre de cette recherche ; aucune stratégie active ni aucun paramètre de trading n'a été changé.
- Avant de coder ou backtester, vérifier les répertoires de résultats locaux non publiés et confirmer qu'un essai équivalent n'existe pas déjà. Le registre sur GitHub n'est pas à lui seul une preuve exhaustive de tous les essais locaux.
