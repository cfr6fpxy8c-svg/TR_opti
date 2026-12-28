# 04 — Architecture cible et budget IA

Date : 28 décembre 2026  
Statut : estimation fondée sur les tokens historiques déclarés et les tarifs publics observés ; ce n'est pas une facture Google Cloud.

## 1. Coût mesuré à partir des logs historiques

Les snapshots contiennent 188 analyses pour `ai_analyst` et 202 pour `ai_combo`, soit 390 analyses sauvegardées.

Pour estimer le coût modèle, on applique aux métriques historiques les tarifs standards actuellement affichés pour Gemini 3.5 Flash sur l'endpoint global : **1,50 $ / million de tokens d'entrée et 9 $ / million de tokens de sortie (réponse + raisonnement)**. Source officielle : [tarification Google Cloud Model Garden](https://cloud.google.com/model-garden/pricing).

| Élément | Analyste 4H | Analyste 4H + 1H | Total |
|---|---:|---:|---:|
| Analyses historiques | 188 | 202 | 390 |
| Tokens d'entrée déclarés | 758 651 | 848 040 | 1 606 691 |
| Tokens totaux déclarés | 2 164 305 | 2 422 670 | 4 586 975 |
| Coût estimé du modèle | 13,79 $ | 15,44 $ | **29,23 $** |

Calcul estimatif :
- entrée = tokens d'entrée × 1,50 $ / 1 000 000 ;
- sortie + raisonnement estimés = (tokens totaux − tokens d'entrée) × 9 $ / 1 000 000.

Cette méthode attribue tous les tokens hors entrée au tarif de sortie/raisonnement. La facture exacte peut diverger selon les catégories de tokens réellement facturées, les changements de prix, les appels échoués/réessais et les autres SKU. Le dépôt ne contient pas l'export Google Cloud Billing : **29,23 $ est une estimation, pas une dépense certifiée**.

La période sauvegardée va du 4/5 novembre au 7 décembre 2026. À cadence semblable, l'équivalent mensuel est de l'ordre de **25–30 $/mois pour les deux analystes**, avant d'éventuels frais de grounding Search et en supposant la même volumétrie. La stratégie actuelle n'a pas besoin de cette cadence d'appel pour produire les signaux déterministes.

## 2. Coût de Google Search / grounding

Les snapshots gardent un champ `queries`, mais ce champ de réponse ne suffit pas à reconstituer avec certitude la facturation Search. Il n'est pas la source de facturation et tous les appels peuvent ne pas être représentés. La tarification officielle indique actuellement un quota de **5 000 requêtes Search gratuites par mois agrégées pour les modèles Gemini 3**, puis un tarif par requête au-delà (voir la même [page officielle de tarification](https://cloud.google.com/model-garden/pricing)). La comptabilité et le projet Cloud réels restent l'autorité ; vérifier l'export Billing avant de réactiver la recherche web.

Le coût du modèle et celui du grounding doivent être suivis séparément. Une recherche web large à chaque clôture n'est pas nécessaire : commencer par des données déjà ingérées ou des événements reconnus par des règles, puis n'appeler l'IA que si un candidat a besoin d'une interprétation.

## 3. Budget cible pour le premier test

Le plafond proposé pour le premier test est **5 $/mois de coût LLM estimé**, à confirmer avec l'utilisateur avant toute activation du modèle. La recherche est d'abord effectuée en mode historique / shadow, sans ordres. Si le seuil est atteint, le système arrête les nouveaux appels IA jusqu'à la période suivante ; la stratégie sans IA continue normalement.

Pour tenir ce budget :
- ne pas analyser une clôture 4H sans nouveau candidat ni événement significatif ;
- au maximum un appel par nouveau candidat ou événement, avec déduplication et cache de contexte par `symbol + event_id + timeframe + prompt_version` ;
- limiter l'entrée à une fiche de faits compacte et les sorties à quelques champs JSON ; `maxOutputTokens=8192` est surdimensionné pour un simple veto ;
- utiliser le modèle Flash-Lite approprié si la tâche est extraction / classification simple, après validation de qualité ; les prix publics affichés pour Gemini 3.5 Flash-Lite sont plus faibles que ceux de Gemini 3.5 Flash ;
- ne demander un grounding Search que pour les événements pour lesquels des sources à jour sont réellement nécessaires ;
- une seule tentative automatique contrôlée ; pas de boucle qui relance une réponse ambiguë sans compteur ni limite ;
- enregistrer tokens, durée, modèle, requêtes/search, coûts estimés et taux d'abstention.

Ne pas économiser en supprimant la traçabilité ou en renonçant aux coûts de transaction du backtest. L'IA doit être évaluée sur la performance nette, après frais de trading.

## 4. Architecture recommandée

```text
Snapshot marché et stratégie
    |
    v
Moteur déterministe -> aucun signal ? -> zéro appel IA
    |
 candidat admissible / événement pertinent
    v
Règles de déclenchement + cache + budget
    |
    v
Contexte structuré horodaté + sources autorisées
    |
    v
LLM étroit : PASS / VETO / ABSTAIN + code motif + preuves
    |
    v
Validateur strict (schéma, source, fraicheur, latence)
    |
    v
Décision shadow consignée; le moteur de risque conserve l'autorité
    |
    v
Évaluation des résultats et comparaison avec baseline
```

Le LLM n'a pas accès à la clé de trading, à l'API d'ordre ni au mécanisme de sizing. En cas d'échec, la décision IA est « abstention » et le comportement est déterminé par la politique pré-enregistrée. Aucune stratégie ne doit être activée uniquement parce que le modèle répond `PASS`.

## 5. Pistes d'optimisation du coût et de la valeur

1. **Réduire le nombre d'appels avant de réduire la qualité.** Le meilleur levier est de ne pas analyser des bougies sans signal à filtrer.
2. **Réduire la portée de l'appel.** Une seule question ciblée est moins coûteuse et plus facile à évaluer que plusieurs prédictions indépendantes et un portefeuille.
3. **Cache/déduplication.** Le même événement ou une même source ne doit pas être retraité plusieurs fois pour les mêmes actifs et horizons.
4. **Séparer les outils.** Le code numérique traite les indicateurs ; le LLM traite seulement le contexte non structuré. Les résultats Polairyx peuvent être importés comme données horodatées plutôt qu'obtenir une nouvelle recherche sur chaque appel.
5. **Mesurer latence et coût complet.** Une réponse à plus de 60 secondes peut arriver après le signal ; le coût inclut aussi les données et l'opération du système.
6. **Évaluer le gain marginal.** Le budget par 100 candidats et la différence d'espérance nette sont suivis ensemble.

## 6. Limites

- Les prix changent : ce tableau doit être recalculé avant activation.
- Les tokens historiques sont ceux exposés par l'API, non un export de facturation.
- Les dépenses de Cloud Run, stockage, données, observabilité et opérations ne sont pas incluses.
- Aucune augmentation de capital ni économie de coûts n'est garantie.
- Le budget de 5 $/mois est un garde-fou de test proposé ; il ne signifie pas que le test pourra conclure avec si peu d'appels.


## 7. Garde-fous opérationnels du prototype CARM

La première implémentation ne déclenche aucun LLM pendant le scan régulier : le meta-labeler numérique est local et le rapport est recalculé en walk-forward. La recherche de facteurs Vertex AI ne peut être lancée que par un dispatch manuel explicitement activé.

Pour cette recherche uniquement :
- modèle fixe : `gemini-3.5-flash`, endpoint global ; l'appel ne contient aucun outil de grounding ou Google Search ;
- prompt limité à 12 000 caractères, réponse limitée à 512 tokens ;
- réservation avant requête de 0,04 USD, 100 appels maximum et 4,00 USD réservés maximum par mois UTC ;
- un échec, un timeout ou une réponse invalide ne rend pas la réservation ;
- le journal mensuel est persisté avant le réseau dans `data/carm.json`, puis publié avec le rapport ;
- coût estimé calculé à partir de `usageMetadata` ; si les tokens manquent, estimation de repli prudente. Cette estimation n'est pas une facture.

Le prix de référence vérifié le 28/12/2026 pour Gemini 3.5 Flash sur l'endpoint global est de 1,50 USD par million de tokens en entrée et 9 USD par million en sortie, raisonnement inclus. Le modèle a un identifiant officiel `gemini-3.5-flash`. Sources officielles : [page modèle](https://docs.cloud.google.com/gemini/platform/models/gemini/3-5-flash) et [tarification Google Cloud](https://cloud.google.com/model-garden/pricing). Les prix peuvent évoluer ; recalculer la réserve avant de changer de modèle ou de paramètres.

La limite de 4 USD est un plafond de réservation interne aux appels de recherche CARM, pas un mécanisme de quota Google ni une garantie de facture maximale. Les autres composants et SKU du projet GCP ne sont pas inclus. Le contrôle final reste l'export Cloud Billing. Ne pas réactiver les anciens analystes Gemini dans le workflow : ils effectuaient des appels récurrents et du grounding, hors de ce compteur.
