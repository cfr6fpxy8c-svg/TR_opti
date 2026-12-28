# Dossier IA — TR_opti

**État : prototype CARM en shadow, sans effet sur les trades.** Le modèle numérique walk-forward est implémenté dans `scanner/carm.py`. La recherche de facteurs via Vertex AI est lancée uniquement à la demande, sans grounding Search et avec réservation mensuelle plafonnée côté application. Les anciens analystes restent désactivés dans `config/strategy.json`; aucun modèle ne modifie les signaux ni n'autorise un ordre réel.

## Objectif

Déterminer si une couche IA améliore **l'espérance nette des décisions de trading par rapport à une stratégie identique sans IA**, après frais, funding, spread et slippage. L'IA doit ajouter une information ou une capacité qu'un indicateur déterministe ou un modèle numérique moins cher ne fournit pas déjà.

## Index

- [01 — Audit du code et des traces historiques](01-AUDIT-EXISTANT.md)
- [02 — Cas d'usage et stratégies IA candidates](02-STRATEGIES.md)
- [03 — Protocole expérimental et critères de décision](03-PROTOCOLE-VALIDATION.md)
- [04 — Architecture cible et budget de coûts](04-COUTS-ET-ARCHITECTURE.md)
- [05 — État de l'art du marché et recherche](05-ETAT-DE-LART-MARCHE.md)
- [06 — Spécification expérimentale CARM](06-STRATEGIE-CARM.md)

## Décision proposée

1. **Priorité recherche : CARM — Context-Aware Risk Meta-labeler**, combiné à une boucle LLM de recherche factorielle hors ligne. Voir les documents 05 et 06.
2. **Ne pas réactiver l'ancien mode tel quel.** Il exécute une recherche web et demande au LLM plusieurs prévisions, décisions de cassure et un portefeuille papier indépendant à chaque analyse.
3. **Runtime : modèle numérique léger pour filtrer les candidats déjà produits** ; LLM uniquement pour traiter un événement textuel précis, avec une réponse structurée et un coût plafonné.
4. **Piste macro / Polairyx :** interroger le modèle uniquement autour d'un événement qui peut changer le contexte d'un signal et à condition de disposer de données horodatées « telles que connues à l'époque ».
5. **Après branchement du moteur :** comparer le filtre au même signal sans IA ; la décision finale reste déterministe.
6. **Boucle de recherche LLM hors ligne :** générer des hypothèses dans une grammaire limitée, puis laisser le moteur déterministe accepter ou rejeter chaque candidat. Pour des variables déjà numériques, un modèle tabulaire est plus adapté et moins coûteux qu'un LLM par trade.

## Règles inviolables

- Aucune action du LLM n'est une autorisation d'ordre.
- Le LLM ne peut modifier ni stop, ni cible, ni levier, ni taille calculée par le moteur de risque.
- Appel échoué, réponse invalide, données périmées, source contradictoire ou délai dépassé = « abstention / pas de nouvel ordre » si ce contrôle devient un prérequis.
- Toute variante est évaluée en shadow / paper avant d'influencer un compte.
- Un résultat directionnel ou un portefeuille IA autonome n'est pas une preuve d'avantage incrémental.
- Les décisions, coûts, versions de prompt et du modèle, données vues, références et outcomes sont conservés pour permettre la reproduction.
- Aucun test IA ne commence avant de vérifier les campagnes historiques locales qui ne figurent pas dans le dépôt public.

## Sources de code

- [scanner/ai_analyst.py](../../scanner/ai_analyst.py)
- [scanner/ai_combo.py](../../scanner/ai_combo.py)
- [config/strategy.json](../../config/strategy.json)
- [Workflow scanner](../../.github/workflows/scanner.yml)
- [Synthèse globale de recherche](../../docs/SYNTHESE-RECHERCHE.md)

Les métriques historiques résumées dans ce dossier proviennent des snapshots `data/ai-analyst.json` et `data/ai-combo.json` générés le 7 décembre 2026. Elles sont un point de départ de l'audit, pas une validation de rentabilité.
