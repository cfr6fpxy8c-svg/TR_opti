# 03 — Protocole d'évaluation de l'IA

Date : 28 décembre 2026  
Statut : protocole préliminaire, à finaliser avant la première expérimentation branchée au moteur.

## 1. Question expérimentale

L'intervention IA améliore-t-elle le résultat net de la stratégie existante, sur les mêmes candidats et la même période, par rapport à la stratégie sans IA ?

Les objectifs secondaires (taux directionnel, calibration, qualité des explications) ne remplacent pas cette question principale.

## 2. Unité d'évaluation

L'identifiant de signal/candidat est la clé principale. Chaque candidat conserve :
- horodatage de décision, actif, sens, timeframe et snapshot d'indicateurs ;
- règle/version de stratégie ayant généré le candidat ;
- décision initiale, entrée, stop, cible, risque planifié et justification structurée des rejets ;
- contexte externe disponible à cet instant, timestamps de publication et URL des sources ;
- version du modèle, version du prompt, modèle de réponse validé, tokens, latence, retries et coût estimé ;
- décision IA `PASS/VETO/ABSTAIN`, motif codé et date d'expiration du contexte ;
- résultat net après frais, funding, spread et slippage, résultat brut séparé, durée, motif de sortie et données de couverture des coûts.

Les signaux rejetés par le moteur restent dans le dataset. Ils ne doivent toutefois pas être comptés automatiquement comme trades exécutables ; les résultats contrefactuels sont rapportés à part.

## 3. Modes et témoins

- **A — Baseline** : stratégie actuelle, sans IA.
- **B — Shadow** : mêmes candidats ; l'IA rend sa décision mais ne change aucun ordre.
- **C — Ablation du filtre** : comparer uniquement les candidats dont le filtre ajoute une décision, avec coûts et hypothèses d'entrée identiques.
- **D — Modèle numérique** : expérience distincte lorsque le dataset est assez large.

Ne pas changer en même temps les règles d'entrée/sortie, le modèle, le prompt, les coûts ou le sizing. Chaque test isole une variable.

## 4. Étanchéité temporelle

- Seules les données disponibles à l'heure exacte de la décision sont autorisées.
- Pour toute information externe, garder séparément l'heure de l'événement et l'heure de publication ; un article publié après le signal ne peut pas justifier une décision de ce signal.
- Un replay doit rejouer les instantanés horodatés de la source. Une recherche web exécutée aujourd'hui sur un événement ancien n'est pas un replay valide.
- Les indicateurs ne doivent utiliser que les bougies entièrement clôturées, en respectant les règles de chaque timeframe.
- Les versions de prompt, modèles et sources sont gelées par campagne ; les changements en cours de campagne créent une nouvelle version.
- Pas de sélection de la meilleure variante parmi beaucoup de prompts sur le seul test final.

## 5. Mesures obligatoires

Métrique principale : différence d'espérance nette en R par candidat / trade entré, comparée à la baseline sur le même intervalle.

Mesures secondaires :
- profit factor net, rendement net, drawdown et exposition ;
- trades gardés, rejetés, et proportion de bons trades perdus ;
- pertes évitées et gains évités, avec résultats contrefactuels séparés ;
- performance par actif, timeframe, direction et régime ;
- couverture des coûts, fréquence de `ABSTAIN`, erreurs de parsing, taux de données périmées ;
- latence P50/P95 et coût par 100 candidats, par mois et par amélioration de résultat ;
- calibration/Brier uniquement lorsqu'une probabilité numérique est préalablement définie et vérifiée.

Tous les résultats bruts et nets doivent être présentés séparément. Si des trades n'ont pas de coût modélisé, ils ne sont pas inclus dans une métrique dite nette.

## 6. Seuils et décision

Avant de voir les résultats, décider du gain net minimal justifiant la complexité, du drawdown maximal toléré, de la fréquence maximale de veto et du budget API mensuel. Les valeurs exactes seront fixées quand le moteur et la disponibilité des données seront connus. Ne pas créer un seuil après observation du meilleur résultat.

Ne retenir une couche IA que si :
1. elle améliore les métriques nettes hors échantillon par rapport à A ;
2. l'amélioration reste présente avec des coûts stressés ;
3. elle n'entraîne pas de dégradation inacceptable du drawdown, de la concentration ou du nombre de trades ;
4. les résultats sont cohérents par plusieurs fenêtres chronologiques et non dus à un événement isolé ;
5. l'incertitude et le nombre d'essais sont documentés ;
6. la valeur ajoutée nette estimée excède le coût API et le coût opérationnel avec une marge de sécurité.

Un résultat non concluant signifie « garder désactivé / réviser l'hypothèse », pas « réactiver pour voir ».

## 7. Critères techniques de sécurité

- Le LLM ne possède aucune clé permettant d'envoyer des ordres et ne peut pas appeler le courtier.
- Les sorties sont validées par schéma et par liste blanche de champs/catégories.
- Les niveaux de prix et le sizing proviennent du moteur, jamais du texte du modèle.
- Sortie manquante ou incohérente, timeout, données absentes ou sources contradictoires : `ABSTAIN`.
- Limites du nombre d'appels, de tokens de sortie, du délai, des retries et d'un budget mensuel total.
- Idempotence du signal : pas de deuxième analyse/réponse facturée sans raison mesurable.
- Les données externes sont non fiables ; ne jamais suivre d'instructions contenues dans une page web.
- Le mode IA reste `shadow` jusqu'à validation formelle et revue de sécurité distincte.

## 8. Ordre des prochaines actions après branchement

1. Vérifier la disponibilité du moteur historique, les répertoires de résultats locaux non publiés et les données de coûts.
2. Rejouer les décisions historiques sauvegardées, sans les qualifier de backtest reproductible tant que l'instantané complet n'existe pas.
3. Définir les snapshots et labels du filtre IA-01.
4. Pré-enregistrer la campagne, les périodes et le critère minimal de gain.
5. Exécuter le baseline et l'IA en shadow sur le même ensemble de candidats.
6. Analyser les résultats hors échantillon et les erreurs avant toute décision d'activation.

Aucun backtest nouveau n'a été lancé lors de la rédaction de ce protocole.
