# 02 — Cas d'usage et stratégies IA candidates

Date : 28 décembre 2026  
Statut général : hypothèses à valider après branchement du moteur ; aucun backtest IA nouveau n'a été exécuté.

## Principe de choix

## IA-00 — CARM : meta-labeler contextuel des signaux existants

**Priorité : P0 pour la recherche après branchement du moteur.**  
**Statut : hypothèse architecturale à tester, pas une stratégie approuvée.**

Le rapport [05 — État de l'art](05-ETAT-DE-LART-MARCHE.md) compare les approches du marché et les travaux récents. La recommandation est de **ne pas demander au LLM une décision de trading complète**. Le moteur existant détermine côté, entrée, stop et sortie ; un modèle tabulaire apprend à estimer l'espérance en R net de ce candidat. Un LLM n'est appelé qu'en présence d'un événement textuel pertinent et horodaté, ou hors ligne pour proposer des facteurs.

Ce modèle secondaire prend ou passe un signal déjà formé. Les hard gates de qualité des données, liquidité, coût, levier, risque et état de l'exchange restent absolus ; l'IA ne les contourne jamais. Aucun LLM ne choisit de taille, de stop ou de cible.

La spécification détaillée est [06 — CARM](06-STRATEGIE-CARM.md). C'est la première candidate à soumettre à une comparaison « baseline vs modèle numérique vs modèle numérique + caractéristiques événementielles ». Aucun backtest IA nouveau n'a été exécuté.

Le LLM est justifié quand la tâche a une composante non structurée (texte de publication, annonce, événement, contradiction entre sources) que les indicateurs classiques ne capturent pas aisément. Pour les nombres OHLCV, RSI, volume, funding, spread ou rendement historique, privilégier les calculs déterministes et, lorsque les données le permettent, un modèle statistique numérique. Éviter de payer un LLM pour refaire des calculs déterministes.

## IA-01 — Filtre de risque contextuel sur un signal existant

**Priorité : P1 — meilleur premier test.**  
**Coût visé : faible à modéré**, car on ne déclenche l'analyse que sur un nouveau signal éligible et on limite le contexte.

### Hypothèse

À configuration technique constante, des événements ou informations non structurés peuvent identifier certains candidats présentant un risque supplémentaire, par exemple incident d'exchange, hack confirmé, annonce réglementaire majeure, suspension, surprise macro imminente, résultats d'une société après la séance ou source officielle contredisant une rumeur populaire.

Le modèle ne génère pas d'entrée : il doit répondre seulement à la question « le contexte disponible à cet instant fournit-il un motif factuel, fiable et suffisamment important pour bloquer ou différer ce candidat ? ».

### Contrat de réponse à tester

- `decision`: `PASS`, `VETO` ou `ABSTAIN`.
- `reason_code`: catégorie courte et fermée, telle que `confirmed_adverse_event`, `scheduled_high_impact_event`, `conflicting_sources`, `stale_context`, `no_material_context`.
- `event_time_utc`, `published_at_utc`, `source_urls`, `source_quality`, `valid_until_utc`.
- `evidence_summary`: maximum 2 à 3 phrases factuelles, sans sentiment inventé ni pseudo-précision de probabilité.
- `model_id`, `prompt_version`, nombre de tokens, durée et coût estimé.
- Toute donnée nécessaire manquante ou source non fiable entraîne `ABSTAIN`, jamais une supposition.

### Première expérience

Prendre les candidats déjà générés par la stratégie, et comparer sur les mêmes signaux :
A. la stratégie sans IA ; B. l'IA en shadow, qui émet PASS/VETO/ABSTAIN ; C. le résultat contrefactuel des signaux VETO, gardé séparé des transactions exécutables.

Ne pas tester plusieurs styles de prompt ou de seuils sur la même période, puis présenter le meilleur comme une amélioration fiable.

## IA-02 — Agent événementiel macro, avec données Polairyx/externes

**Priorité : P1, après IA-01.**  
**Déclencheur : événement planifié ou nouvelle donnée macro significative, pas chaque bougie.**

Famille candidate : surprise CPI / emploi / décision de banque centrale, combinée à une confirmation des prix et des rendements souverains. Le LLM sert à normaliser le contexte et expliquer l'ambiguïté d'un événement ; les chiffres publiés, le consensus horodaté, l'écart, les rendements et la confirmation de prix restent des données explicitement conservées.

Le protocole doit utiliser le consensus **connu avant publication** et des timestamps point-in-time. Il ne faut pas demander au modèle de reconstruire aujourd'hui les actualités d'une ancienne séance pour simuler ce qu'il aurait su alors.

Sources et hypothèses détaillées : [recherche Polairyx du 28 décembre](../../docs/RECHERCHE-POLAIRYX-2026-12-28.md). La stratégie de surprise CPI y est définie comme candidate, non comme stratégie validée.

Le test initial doit être une ablation :
- prix seul ;
- prix + réaction des rendements ;
- prix + rendements + interprétation structurée par IA (seulement quand le texte ou l'événement apporte un signal distinct).
Les résultats actions, ETF proxy et crypto sont séparés. Si la règle peut être codée intégralement avec les séries de données, le LLM n'a pas besoin d'intervenir dans chaque décision.

## IA-03 — Modèle numérique d'espérance nette conditionnelle

**Priorité : P2 — probablement meilleur que le LLM pour le classement répétitif.**  
**Coût à l'exécution : très faible après entraînement, hors hébergement.**

En utilisant les résultats du moteur, entraîner plus tard un modèle tabulaire pour estimer la distribution des R nets ou le risque de faux breakout à partir de caractéristiques disponibles au moment du signal : actif, timeframe, volatilité, volume relatif, alignement des régimes, funding, distance au niveau, spread, heure, événements horodatés. Cible principale : résultat net après coûts, pas prédiction de hausse à 24 h.

Commencer par une baseline transparente (régression logistique/régression régularisée et calibration de probabilité). N'ajouter un modèle plus complexe que si les données et le hors-échantillon le justifient. Ne pas entraîner sur un snapshot de quelques dizaines de trades ; attendre un historique assez large, et conserver toutes les configurations essayées.

Le LLM peut aider à produire des variables d'événement structurées hors ligne, mais ces variables doivent être reproductibles, datées et évaluées comme un facteur séparé. Un LLM live n'est pas nécessaire pour classer un vecteur de nombres déjà calculés.

## IA-04 — Contrôle de qualité de l'exécution et conditions de marché

**Priorité : P2, après instrumenter l'exécution.**

Estimer de façon déterministe / statistique le spread et le slippage probable, la profondeur disponible et l'impact de l'ordre. Utiliser un LLM uniquement pour classer les anomalies documentées (incident de plateforme, annonce de maintenance, panne d'API) quand ces informations proviennent de sources fiables. Le contrôle final doit être une règle dure du moteur.

Ce cas n'a de valeur qu'avec des logs d'ordres/fills et des données de marché réalistes. Le slippage estimé par comparaison du prix d'entrée simulé au déclencheur ne remplace pas un véritable historique d'exécutions.

## IA-05 — Assistant de recherche hors ligne

**Priorité : utilisable dès maintenant ; pas d'appel LLM par trade.**

L'IA peut rechercher une famille de stratégies, extraire une règle testable, vérifier les doublons dans les registres et produire un protocole pré-enregistré. Ce travail est effectué hors ligne, avec validation humaine, avant que le moteur ne l'implémente ou ne la teste. Il s'intègre à la veille quotidienne déjà documentée de TR_opti. Les hypothèses macro Polairyx peuvent être traitées ainsi avant d'investir dans une intégration.

## Ce qu'il ne faut pas faire au départ

- Ne pas remplacer le signal technique par « le LLM dit long/short ».
- Ne pas garder un portefeuille autonome du modèle comme preuve d'un avantage incrémental.
- Ne pas déduire une probabilité de gain fiable de la conviction en langage naturel.
- Ne pas appeler un modèle pour chaque crypto et chaque bougie quand aucun signal candidat ni événement n'existe.
- Ne pas autoriser le LLM à dépasser les plafonds de risque, modifier un stop ou réessayer un ordre.
- Ne pas confondre performance brute, performance nette, résultat contrefactuel et résultat d'un trade effectivement entré.

## Ordre de priorité recommandé

1. Instrumenter et comparer le **filtre de risque contextuel IA-01** sur les mêmes candidats.
2. Tester **IA-02** sur événements macro spécifiques lorsque les datasets point-in-time sont disponibles.
3. Accumuler des labels fiables puis tester **IA-03**, le classifieur numérique.
4. Approfondir les données d'exécution avant IA-04.
5. Continuer IA-05 en travail de recherche hors ligne, sans budget par trade.
