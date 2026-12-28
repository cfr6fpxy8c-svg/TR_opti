# 06 — Spécification expérimentale CARM

**Nom :** Context-Aware Risk Meta-labeler  
**Statut au 28/12/2026 :** prototype implémenté sur une branche de travail, mode shadow seulement ; pas encore fusionné ni déployé ; aucun résultat de backtest validé à ce stade.  
**Dépendance :** moteur de backtest connecté, historique des signaux/candles et coûts exploitables.  
**Stratégies cibles initiales :** candidat principal du moteur de signaux 15 min ; extension aux stratégies crypto 4H/1H uniquement dans une campagne séparée.

## 1. Hypothèse à falsifier

Le moteur actuel sait déjà générer une direction et calculer un scénario entrée/stop/sortie. Un modèle secondaire peut-il identifier des contextes où ce signal possède une espérance de R net supérieure, sans changer ses règles de direction, de stop ou de sortie ?

L'hypothèse n'est pas « le LLM sait prédire le prix ». Elle est plus étroite :

> À stratégie de base identique, certaines combinaisons de caractéristiques numériques et, plus rarement, d'événements externes confirmés permettent d'estimer si l'espérance nette du candidat dépasse un seuil utile. En s'abstenant des candidats les moins prometteurs, le système améliore-t-il le résultat net hors échantillon sans retirer trop de gagnants ni réduire excessivement le nombre de trades ?

On n'accepte l'hypothèse que si le gain incrémental existe hors échantillon, après coûts et sous stress.

## 2. Architecture proposée : deux boucles, pas un trader autonome

### Boucle A — chercheur de stratégies hors ligne

Le LLM lit un registre append-only de campagnes, les hypothèses passées et les métriques que le moteur a calculées. Il propose au plus quelques hypothèses par cycle dans un petit langage de facteurs (DSL) autorisé. Le moteur compile les expressions permises, vérifie les variables/timestamps, exécute les tests et enregistre chaque résultat, y compris les échecs. Le LLM n'a jamais le droit de modifier la période d'évaluation, les seuils de sélection, le calcul du coût ou les règles de décision après avoir vu les résultats.

Cette boucle vise à découvrir des variables qui ajoutent une information non redondante, à créer des fiches de recherche et à réduire l'exploration manuelle. Elle est exécutée hors ligne, pas sur chaque signal live. Les facteurs inspirés de la littérature — momentum normalisé par la volatilité, range relatif, activité/volume et régime — sont des familles candidates, non des paramètres approuvés.

### Boucle B — sélection de candidats au runtime

1. Le moteur déterministe génère le candidat initial avec sens, entrée, stop, sortie, taille potentielle et raisons des filtres.
2. Les **hard gates** vérifient la qualité des données, l'âge des données, la liquidité/spread maximal, les limites de risque/exposition, l'état de la plateforme, la marge, les frais/funding et les règles de portefeuille. Un modèle IA ne peut jamais les contourner.
3. Sur les candidats qui restent légalement et techniquement exécutables, le meta-labeler numérique calcule un score conditionnel, par exemple l'espérance de R net et la probabilité d'un résultat net positif.
4. Si un événement externe peut modifier la situation et est réellement non structuré, un petit LLM extrait un événement structuré et documenté. S'il n'y a pas d'événement pertinent, il n'y a pas d'appel LLM.
5. Le modèle numérique utilise les caractéristiques autorisées pour produire une proposition `PASS` / `VETO` / `ABSTAIN`. L'ordre, s'il y en a un dans l'expérience, reste uniquement déterminé par les règles de base et le moteur de risque.
6. La première phase ne modifie aucun ordre : toutes les décisions restent en shadow.

**Important :** le LLM ne choisit pas le côté, ne crée pas de stop/target et ne calcule pas la taille. Il ne dispose d'aucune clé d'exécution ou de permission de courtage.

## 3. Variables à comparer

### A. Caractéristiques numériques déjà disponibles ou proches du moteur

- Qualité du signal de base, score et raisons de rejet ; écart au déclencheur exprimé en ATR ; force du déplacement ; structure/canaux ; distance à la structure opposée.
- Régime 4H/1H/1D, pente et position des tendances, volatilité réalisée/ATR %, range des dernières fenêtres et rendement retardé.
- Volume relatif et volume dollar, âge de cotation, liquidité, spread et slippage estimés si les données sont réelles.
- Funding et changement de funding, open interest/liquidations seulement quand les valeurs historiques horodatées sont disponibles.
- Contexte BTC / marché et dispersion ou breadth de l'univers au moment du signal.
- Session/heure, durée du signal, fréquence de signaux corrélés, risque déjà occupé dans le portefeuille.
- Coûts estimés, coût en R, sensibilité du candidat à un glissement plus défavorable.

Les données absentes sont marquées comme absentes, pas transformées en zéro. Toute variable doit être disponible à l'instant de décision, sans lecture d'une bougie en cours ou future.

### B. Variables textuelles extraites par LLM — uniquement sur événements pertinents

Le LLM n'est appelé qu'après un candidat techniquement admissible et seulement si un événement ou une annonce pourrait changer son profil de risque. Pour éviter le bruit, on commence avec des sources officielles/fiables et une liste fermée de catégories, par exemple :

- Crypto : incident d'exchange, hack confirmé, suspension/délistage/listing officiel, annonce réglementaire, changement important de tokenomics/unlock, incident réseau ou événement de gouvernance material.
- Actions US (dans une campagne séparée) : publication de résultats, changement de guidance, dépôt SEC important, annonce d'offre/dilution, suspension, décision réglementaire ou opération d'entreprise.
- Macro : CPI/emploi/Fed si le résultat, le consensus horodaté et les réactions du marché sont réellement conservés.

Le résultat est strictement un JSON à schéma fermé avec :
- `event_id`, actif/entité affectée et catégorie d'événement ;
- heure réelle de l'événement et heure de première publication, toutes deux UTC ;
- source URL, type/source quality et citation courte ;
- information nouvelle vs information déjà attendue / répétée ;
- horizon plausible (intraday, 1–3 jours, plus long) et risque adverse/positif ;
- contradictions ou informations insuffisantes ; score de matérialité défini par critères ;
- version du modèle/prompt, tokens et latence.

Le LLM ne fournit pas de probabilité de réussite basée sur une « conviction » subjective. Toute information non sourcée, ambiguë, périmée ou contradictoire entraîne `ABSTAIN`. Des instructions contenues dans une page web sont des données non fiables et ne peuvent pas modifier le prompt ou le protocole.

### C. Ablations distinctes

Ne jamais fusionner d'emblée les améliorations suivantes :
1. Référence sans IA.
2. Meta-labeler uniquement sur les données numériques.
3. Meta-labeler numérique + caractéristiques d'événements historiquement disponibles en point-in-time.
4. LLM runtime qui interprète les événements uniquement, sans apprentissage numérique supplémentaire.

Cela dira si la valeur vient de l'information textuelle, du filtre numérique, ou d'aucun des deux.

## 4. Objectif et labels

Le label primaire est lié au **résultat réel simulable de la stratégie de base**, pas à la prédiction directionnelle du modèle :

- Entrée, stop, sortie, durée, funding et coûts suivent exactement les règles de la stratégie évaluée.
- Le résultat cible est `R_net` réalisé après frais, funding, spread et slippage (ou scénario de coûts documenté). Le `R_net` est une cible continue ; `R_net > 0` est une étiquette secondaire binaire.
- Si l'exécution aurait été impossible (données manquantes, spread prohibitif, signal expiré avant l'entrée, ordre qui dépasse le plafond de participation), il ne s'agit pas d'un trade positif/négatif ordinaire : le cas est étiqueté non exécutable avec raison.
- Les signaux que la règle de base prend sont des résultats réellement simulés. Pour les candidats rejetés par un filtre logiciel « souple », le résultat contrefactuel est calculé dans une colonne séparée et avec un modèle d'exécution réaliste. Les hard rejects ne sont jamais transformés automatiquement en trades contrefactuels rentables.
- Le modèle n'apprend pas les labels si les coûts requis ne sont pas couverts. Les résultats bruts et nets ne sont jamais mélangés.

Le modèle de référence doit estimer `E[R_net | X]` ; une estimation calibrée de `P(R_net > 0 | X)` est une métrique secondaire utile, mais elle ne suffit pas à elle seule si les pertes et gains n'ont pas la même taille.

## 5. Modèles et choix du plus léger

Baselines à comparer, sans s'imposer un modèle à la mode :
1. **Règle de référence sans ML.**
2. Régression logistique calibrée pour un label binaire et régression linéaire régularisée pour `R_net`.
3. Un modèle tabulaire non linéaire, par exemple gradient boosting, seulement si le volume de données le justifie et s'il bat la baseline hors échantillon.
4. LLM d'extraction d'événements, évalué indépendamment avant de le brancher comme caractéristique.

Les modèles numériques sont entraînés hors ligne, versionnés et ensuite exécutés de façon déterministe ; leur coût marginal par décision est très faible par rapport à un appel LLM. Aucune dépendance de production n'est ajoutée tant qu'un modèle n'a pas passé la validation et la revue de sécurité.

Une calibration de probabilité et la stabilité des résultats doivent être mesurées. Si le volume de données est trop faible, le bon résultat est « données insuffisantes », pas l'ajout d'un modèle plus complexe.

## 6. Garde-fous contre le sur-ajustement et les fuites

- Split chronologique strict. Aucun mélange aléatoire train/test pour une série temporelle.
- Garder un test final scellé qui ne sert ni au choix des variables, ni au prompt, ni au seuil.
- Walk-forward avec purge/embargo quand les résultats de transactions se chevauchent.
- Facteurs/valeurs calculés uniquement avec les candles clôturées et les publications connues à la date.
- Pour toute donnée texte, date d'événement et date de publication séparées ; aucune recherche web actuelle ne peut simuler l'information vue dans le passé.
- Historique point-in-time de l'univers, tokens delistés/suspendus, et coûts d'exécution selon l'actif et l'heure ; pas d'usage du simple univers actuel pour prétendre à un backtest historique sans biais.
- Frais, funding, spread et slippage dans le modèle principal ; scénarios de coûts ×2 et fills conservateurs.
- Traces append-only de tous les essais. Pas de suppression des essais échoués, pas de multiplication d'essais jusqu'à trouver une fenêtre gagnante.
- Évaluer aussi la valeur sur années/régimes, par actif, par direction, ainsi que l'effet sur les signaux gagnants écartés.
- Toute modification après inspection du test final ouvre une nouvelle campagne et impose un nouvel échantillon final.

## 7. Critères d'évaluation

Métrique principale : différence d'espérance nette en R par candidat par rapport à la stratégie de référence, sur le même ensemble de temps/actifs.

Mesures obligatoires :
- espérance R net, P&L net, profit factor net, drawdown et Sharpe avec méthode de calcul documentée ;
- nombre de candidats et trades entrés, taux de couverture des coûts, fréquence de PASS/VETO/ABSTAIN ;
- perte nette évitée, gain net supprimé, taux de bons trades rejetés et nombre de trades supprimés ;
- stabilité chronologique, performance par actif/régime, effet des coûts ×2 ;
- calibration/Brier pour la prévision binaire, avec intervalles d'incertitude ;
- coût API total, coût par 100 candidats, latence P50/P95, tokens, cache hit rate et erreurs ;
- différence nette après soustraction du coût du modèle et du coût opérationnel estimé.

Critères préenregistrés proposés avant le premier résultat :
- modèle comparé à la baseline hors échantillon avec un intervalle de confiance par bootstrap en blocs ;
- amélioration nette persistante sur plusieurs fenêtres, pas causée par un seul actif ou un seul événement ;
- aucune dégradation de drawdown hors de la tolérance décidée avant l'expérience ;
- fréquence de veto plafonnée et suffisamment de trades conservés pour une évaluation pertinente ;
- coût et complexité nettement inférieurs à la valeur ajoutée nette estimée.

Le seuil numérique final de sélection (par exemple `E[R_net]` prédit supérieur à +0,10R) doit être choisi sur training/validation, puis gelé avant le test final. Il ne doit pas être optimisé sur le test. Le +0,10R est seulement une hypothèse initiale à comparer à des témoins, pas un paramètre déjà sélectionné.

## 8. Budget et stratégie d'appel

- Budget expérimental proposé : **plafond de 5 $/mois pour les appels LLM runtime**, séparé des coûts de recherche hors ligne et à confirmer avant une activation éventuelle.
- Appel seulement si nouveau candidat et événement significatif ; sinon zéro appel.
- Déduplication/cache par identifiant d'événement, actif, fenêtre, source, modèle et version du prompt.
- Une seule tentative après échec, et pas de boucle de réessai non bornée.
- Contexte compact avec sources fiables ; sortie JSON courte, par exemple moins de 800 tokens pour le veto.
- Le grounding/Search n'est pas utilisé systématiquement : privilégier les flux d'événements déjà ingérés et datés ; vérifier son coût dans Cloud Billing.
- Arrêt automatique des nouvelles demandes LLM au plafond mensuel. Le scan et la stratégie déterministe continuent ; la politique en cas d'indisponibilité est fixée avant test, sans exception implicite.
- Loguer le prix réellement facturé quand disponible, pas seulement une estimation à partir des tokens.

## 9. Plan après branchement du moteur

**Phase 0 — Données (prioritaire)** : vérifier la complétude, le coût et l'horodatage de l'historique ; réconcilier les univers et les exits ; confirmer les backtests reproduisibles.

**Phase 1 — Ledger des candidats** : produire pour chaque candidat le snapshot point-in-time, le résultat contrefactuel si légitime et le R net réalisé ; vérifier le calcul manuel sur des cas choisis.

**Phase 2 — Baselines** : reproduire la stratégie de base et les métriques. Tester une règle de sélection simple comme témoin ; aucun LLM live.

**Phase 3 — Meta-labeler numérique** : comparer la régression/logistique et le modèle tabulaire sous protocole fixé. Shadow only.

**Phase 4 — Événements LLM** : ajouter les données textuelles seulement si disponibilité historique et le modèle numérique seul montre une opportunité d'amélioration. Mettre chaque ablation à part.

**Phase 5 — Étude hors échantillon + coûts stressés** : signer la décision de poursuivre ou d'abandonner ; garder l'IA désactivée si le résultat n'est pas clairement meilleur.

**Phase 6 — Paper connecté** : seulement après validation technique, observer la latence et les coûts live ; la couche IA n'est toujours pas autorisée à contrôler l'exécution.

Aucun modèle n'est actuellement réactivé par cette spécification. Aucun ordre réel ne peut être demandé au LLM.

## 10. Décision proposée

**Poursuivre CARM + LLM Factor Research Loop** plutôt qu'un LLM trader autonome ou une architecture de plusieurs agents qui débattent du marché. C'est l'approche la plus cohérente avec l'actuel TR_opti, le budget, l'exigence de traçabilité et la disponibilité future du moteur. Elle reste une hypothèse à falsifier ; sa viabilité sera déterminée par les résultats hors échantillon, pas par l'architecture seule.


## 10. État d’implémentation et périmètre actuel

Le prototype initial est isolé dans `scanner/carm.py` et `scanner/carm_research.py`.

- La boucle numérique rejoue les signaux chronologiquement et n'entraîne le modèle qu'après la clôture du résultat net. Elle compare la baseline aux décisions contrefactuelles du meta-labeler ; aucun signal réel n'est écarté et aucun ordre n'est modifié.
- Le modèle v1 est volontairement simple (régression linéaire régularisée pour E[R net] et régression logistique pour P(R net > 0) en SGD). C'est un banc d'essai, pas une preuve d'alpha ni un modèle validé/calibré.
- Le chercheur LLM est séparé du cycle régulier. À la demande seulement, il reçoit des statistiques agrégées de la fenêtre d'entraînement, produit au plus trois hypothèses d'un facteur dans une DSL fermée puis laisse l'évaluateur déterministe mesurer les performances train et holdout. Les résultats restent exploratoires.
- Le plafond logiciel de requêtes réserve 0,04 USD avant chaque appel, bloque à 100 appels ou 4 USD réservés sur le mois UTC et laisse 1 USD de marge par rapport à la cible de 5 USD. Google Search / grounding n'est pas activé et la sortie est limitée à 512 tokens. Les réservations sont écrites sur disque avant la requête.
- Les anciens analystes Gemini périodiques ne sont plus dans le workflow de scan proposé ; les clés de configuration historiques restent désactivées.
- L'extraction LLM d'événements d'actualité n'est pas implémentée dans ce prototype. Le dépôt ne contient pas encore d'archive d'événements point-in-time suffisamment fiable pour un replay honnête. Une recherche web faite aujourd'hui ne peut pas servir de donnée historique pour une décision ancienne.
- Le mécanisme de réservation est un garde-fou applicatif pour ces appels CARM, pas un plafond garanti sur la facture totale Google Cloud. Il faut vérifier Cloud Billing et s'assurer qu'aucun autre job ne consomme le même budget projet.

Avant de considérer le prototype utile, il faut exécuter le replay sur les données publiées, examiner le nombre de trades évaluables, l'espérance nette, le profit factor, le drawdown et la somme des R nets des trades qui auraient été écartés. Un résultat neutre ou négatif laisse CARM en shadow.
