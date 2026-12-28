# 05 — État de l'art : ce que le marché et la recherche font réellement

Date : 28 décembre 2026.  
Objectif : sélectionner une approche pertinente pour TR_opti, pas reproduire les promesses commerciales d'un « AI trader ».

## Synthèse décisionnelle

La meilleure architecture à tester n'est pas un ensemble de LLM qui votent long/short à chaque bougie. C'est un système à deux boucles, séparées :

1. **Boucle hors ligne de recherche** : un LLM propose des hypothèses et des facteurs encadrés par une grammaire limitée ; notre moteur déterministe calcule les résultats et les coûts, impose les fenêtres train/validation/test, enregistre aussi les échecs et conserve l'historique append-only. Le LLM ne peut pas modifier le protocole de sélection.
2. **Boucle de trading déterministe** : la stratégie existante génère le côté, le stop et la sortie. Un modèle numérique léger, appris sur les résultats historiques, estime si le candidat garde une espérance nette suffisante. Le LLM intervient seulement quand un texte/event réellement non structuré ajoute une information utile et disponible à l'instant de décision.

L'hypothèse live à tester est donc un **meta-labeler contextuel des signaux existants**. Le LLM sert d'abord de chercheur hors ligne et d'extracteur d'événements rares, non de trader autonome.

## 1. Ce qui se fait sur le marché

### Plateformes et outils

- [Public Pro](https://www.theverge.com/ai-artificial-intelligence/1056406/public-pro-ai-native-trading-platform), annoncé le 15 décembre 2026, met l'accent sur l'assistant capable de créer des outils personnalisés, des vues marché et des workflows/agents qui surveillent les marchés. Cela montre une tendance vers la création de flux de travail et d'outils pilotés par IA, mais ne constitue pas une preuve indépendante que l'IA fournit de l'alpha.
- [LSEG / Reflexivity](https://www.wsj.com/business/lseg-backs-startup-reflexivity-in-push-to-bring-ai-agents-to-trading-floors-028ad93c), annoncé en décembre 2026, relie entreprises, chaîne d'approvisionnement, matières premières et événements pour accélérer la recherche financière et tester des hypothèses. Le positionnement est la recherche contextualisée et la cartographie d'information, pas « un prompt devine le prochain prix ».
- [TradingAgents](https://arxiv.org/abs/2412.20138) illustre la tendance multi-agents (analystes fondamentaux, sentiment, techniques, bull/bear et risque). C'est intéressant comme organisation du travail, mais ajouter des agents accroît latence, tokens et complexité ; leur vote n'est pas une preuve d'avantage net.
- Les agents commerciaux tels que [Runbot](https://runbot.io/whitepaper) mettent en avant la stratégie écrite en langage naturel, le backtest, l'optimisation et l'exécution outillée. Les chiffres de performance de pages commerciales sont des affirmations du fournisseur et doivent être reproduits indépendamment avant d'être crus.

**Lecture pour TR_opti :** utiliser l'IA pour structurer et tester une méthode de recherche ainsi que traiter quelques sources non structurées. Ne pas acheter ni construire un agent autonome simplement parce que l'interface et les explications paraissent convaincantes.

## 2. Travaux empiriques les plus pertinents

### A. Recherche factorielle guidée par LLM, mais évaluée par un moteur déterministe

**Huang, Fan, Hu & Ye, “From Hypotheses to Factors: Constrained LLM Agents in Cryptocurrency Markets” (arXiv, 29 avril 2026)**  
[Texte et résultats](https://arxiv.org/html/2604.26747)

Le cadre fait proposer à l'agent des hypothèses falsifiables et des recettes dans un DSL limité. Le moteur, lui, calcule les facteurs, impose les règles d'évaluation, garde les expériences négatives et scelle l'échantillon hors test. Sur un jeu quotidien crypto 2020–2025, les auteurs déclarent un portefeuille égal-pondéré long-short composé de facteurs ayant un Sharpe 1,55 en test hors échantillon et un rendement annualisé déclaré de 44,55 %, après un coût unidirectionnel de 5 points de base.

**Le chiffre ne doit pas être transposé dans notre bot.** Il s'agit d'un préprint, de données quotidiennes CoinMarketCap et d'un portefeuille cross-sectionnel long-short. L'alpha est concentré dans les actifs plus petits et moins liquides ; la version pondérée par capitalisation performe mal. Dans leur tableau, le quintile long seul affiche encore un rendement annualisé négatif, alors que le long-short est positif. La sensibilité aux coûts mérite un regard critique : le tableau de frais affiche un Sharpe qui descend à 0,57 avec un taux de frais de 0,1 %, puis à 0,46 avec 0,3 %, très loin du Sharpe 1,55 cité pour l'autre configuration. C'est très différent d'un signal directionnel BTC/ETH/XRP/BNB/SOL sur contrats perpétuels avec frais, funding, marge et contraintes de positionnement. La leçon utile est surtout la discipline de recherche : DSL contraint, trace des échecs, diversité des facteurs et séparation stricte entre découverte et test final.

### B. Écrire une règle une fois, plutôt que demander au LLM sa décision tous les jours

**Shen, Guan, Wang & Eiers, “Writing Rules and Returns-Only Inputs for Better Evaluation of LLM Trading Agents in Financial Backtests across Three Markets” (arXiv, 11 décembre 2026)**  
[Préprint](https://arxiv.org/html/2612.17914)

Les auteurs rapportent que demander au LLM de produire une règle fixe à exécuter par un programme surpasse les décisions quotidiennes dans 27 des 36 paires récentes actif/cadrage, avec un turnover et un drawdown plus faibles ; l'approche fixe utilise environ 15 fois moins de tokens. Le résultat varie selon l'actif, le contexte et la fenêtre et reste une étude préliminaire, pas une garantie de rentabilité.

**Application :** investir le budget LLM dans une recherche hors ligne et des règles gelées ; ne pas payer pour une nouvelle dissertation à chaque bougie.

### C. Les LLM peuvent produire un code qui s'exécute mais qui ne fait pas ce qui est demandé

**Wang, Wang & He, “MintEval: Do LLMs Implement the Trading Strategy You Asked For?” (arXiv, 2 octobre 2026)**  
[Préprint et benchmark](https://arxiv.org/html/2610.03080)

Dans leur benchmark de 800 tâches sur BTCUSDT 15 min, des implémentations qui compilent divergent souvent du comportement demandé. Sur le sous-ensemble de référence, 79,2 % des implémentations dont la spécification est lue correctement divergent de plus de 10 % des barres actives ; des erreurs silencieuses concernent notamment des stops ré-ancrés à chaque bougie ou des filtres multi-timeframes qui lisent une bougie non clôturée.

**Application :** le LLM n'a jamais le droit de réécrire librement les règles live. Les règles générées hors ligne doivent être transformées en recette limitée, exécutées bar par bar et comparées à une implémentation de référence. Les tests unitaires seuls ne suffisent pas.

### D. Un pipeline hybride texte + modèle spécialisé peut être préférable à un LLM sur chaque document

**Stübinger & Wöhner, “Hybrid Sentiment Analysis in Financial Markets: Multi-Stage LLM Integration for Market-Neutral Alpha Generation”, AI (13 avril 2026)**  
[Article](https://www.mdpi.com/2673-2688/7/4/138)

Le pipeline filtre un grand volume de textes avec un modèle de sentiment spécialisé, puis appelle Gemini uniquement sur les candidats dépassant un seuil ; les événements sont classés par nouveauté et pertinence contextuelle, avec des timestamps et des règles de marché. Les auteurs déclarent un backtest de 16 ans, mais reconnaissent que les coûts sont fixes, les coûts d'emprunt omis et le slippage variable en forte volatilité mal reproduit. Il faut prendre leurs résultats comme une preuve de concept méthodologique, pas comme une performance à attendre chez nous.

**Application :** un modèle léger / filtre déterministe réduit le flux ; un LLM arbitre seulement les cas ambigus à forte importance.

### F. Recherche de facteurs sensible au coût, pas seulement au rendement brut

**Nagireddy, “Execution-Aware Alpha Mining: Teaching LLM Factor Agents to Account for Trading Costs” (SSRN, révision du 13 octobre 2026)**  
[Préprint SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7498983)

Dans cette étude, l'agent explore des facteurs actions dans un univers point-in-time et reçoit le feedback d'un moteur incluant spread et impact. La recherche qui ignore les coûts aboutit à un turnover annoncé de 36–103 % par jour et perd le capital dans les catégories étudiées malgré des Sharpe bruts positifs. Le feedback pénalisant les coûts réduit le turnover à 1,4–3,9 % dans la condition guidée. Seule la graine low-volatility devient rentable dans la description des auteurs, et une version lissée/rebalancée manuellement obtient des résultats comparables.

C'est un working paper, pas une preuve que le LLM possède une capacité prédictive unique. Mais il soutient une règle de conception essentielle : **le coût net doit faire partie de l'objectif de recherche dès le premier essai**. Si une transformation simple faite sans LLM donne le même résultat, il faut garder la transformation simple.

### E. L'approche classique du meta-labeling

La méthode [triple-barrier et meta-labeling](https://mlfinpy.readthedocs.io/en/stable/Labelling.html), associée à *Advances in Financial Machine Learning* de Marcos López de Prado, conserve un modèle primaire pour la direction, puis entraîne un second modèle à prendre ou à passer un pari et, éventuellement, à calibrer sa taille. Le second modèle apprend à partir des résultats du premier plutôt que de prédire une direction à partir de zéro.

**Application :** c'est une bonne traduction technique de ce que TR_opti veut obtenir : garder notre stratégie explicite et apprendre les contextes dans lesquels ses signaux ont ou non une espérance nette.

## 3. La stratégie à tester pour TR_opti

### Nom de recherche

**CARM — Context-Aware Risk Meta-labeler**, adossé à un **LLM Factor Research Loop** hors ligne.

Il ne s'agit pas encore d'une stratégie validée ; c'est la meilleure candidate architecturale identifiée pour l'expérimentation.

### Pourquoi elle est plus pertinente

- Elle part de notre actif le plus précieux : les règles d'entrée/sortie et l'historique du moteur existant.
- Elle se concentre sur le point où une IA peut créer de la valeur mesurable : décider de prendre ou de passer un candidat déjà formé, selon des caractéristiques et informations supplémentaires.
- Le modèle numérique opère à coût marginal minime sur des variables numériques ; le LLM n'est appelé que pour un événement texte pertinent ou pour proposer des hypothèses hors ligne.
- Le résultat attendu est mesurable en R net, nombre de trades perdants évités, bons trades rejetés, frais et drawdown, au lieu de s'évaluer sur la qualité subjective des explications.

Voir [06 — Spécification CARM](06-STRATEGIE-CARM.md) pour les détails d'entrée, d'étiquetage, d'expérimentation et de garde-fous.

## 4. Famille de facteurs inspirée de la littérature — sans recopier aveuglément

Le préprint crypto d'avril 2026 suggère de tester des interactions entre momentum retardé, volatilité, amplitude des ranges et liquidité/volume. Dans TR_opti, cela deviendrait un **rang transversal des candidats déjà admissibles**, après un seuil de liquidité minimum non négociable, avec des facteurs calculés uniquement à partir de données déjà clôturées :

- force de la tendance / rendement retardé normalisé par la volatilité ;
- range réalisé relatif aux autres actifs de l'univers ;
- changement de volume / volume dollar, sans confondre volume faible et bonne liquidité ;
- coût estimé de transaction et capacité disponible ;
- régime BTC, funding et autres variables de dérivés seulement si elles sont bien horodatées.

Ne pas adopter un facteur « petites capitalisations / faible liquidité » comme règle d'entrée : c'est justement le point qui rend la performance du préprint difficile à transposer au trading perpétuel et augmente le risque de frais et de capacité.

Le LLM est utilisé pour proposer et formaliser des combinaisons limitées de ces facteurs ; le moteur juge. On garde les facteurs qui apportent une information non redondante hors échantillon, pas le meilleur résultat isolé parmi des centaines de paramètres.

## 5. Sources et dates

- Huang et al., *From Hypotheses to Factors: Constrained LLM Agents in Cryptocurrency Markets*, arXiv:2604.26747, 29/04/2026 — [HTML](https://arxiv.org/html/2604.26747).
- Nagireddy, *Execution-Aware Alpha Mining*, SSRN:7498983, révision 13/10/2026 — [page SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7498983).
- Shen et al., *Writing Rules and Returns-Only Inputs for Better Evaluation of LLM Trading Agents in Financial Backtests across Three Markets*, arXiv:2612.17914, 11/12/2026 — [HTML](https://arxiv.org/html/2612.17914).
- Wang et al., *MintEval*, arXiv:2610.03080, 02/10/2026 — [HTML](https://arxiv.org/html/2610.03080).
- Stübinger & Wöhner, *Hybrid Sentiment Analysis in Financial Markets*, AI 2026, 7(4), 138, publication 13/04/2026 — [article](https://www.mdpi.com/2673-2688/7/4/138).
- López de Prado, *Advances in Financial Machine Learning*, 2018 ; concepts disponibles dans [MlFinPy](https://mlfinpy.readthedocs.io/en/stable/Labelling.html).
- Marché des agents : [The Verge / Public Pro, 15/12/2026](https://www.theverge.com/ai-artificial-intelligence/1056406/public-pro-ai-native-trading-platform) ; [WSJ / LSEG–Reflexivity, décembre 2026](https://www.wsj.com/business/lseg-backs-startup-reflexivity-in-push-to-bring-ai-agents-to-trading-floors-028ad93c).

## Décision

Ne pas réactiver les anciens analystes généralistes tels quels. Priorité au CARM et à la boucle de recherche LLM contrainte, en mode test historique/shadow, après branchement du moteur et audit des données. Aucune valeur de performance publiée ci-dessus n'est traitée comme preuve que CARM sera rentable. Aucun backtest nouveau n'a été exécuté et aucune stratégie active n'a été modifiée pendant cette recherche.
