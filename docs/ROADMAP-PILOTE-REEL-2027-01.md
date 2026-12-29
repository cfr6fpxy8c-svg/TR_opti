# TR_opti — Roadmap vers un premier pilote réel

**Version :** 1.0  
**État au :** 29 décembre 2026  
**Date cible de décision GO / NO-GO :** vendredi 29 janvier 2027  
**Périmètre :** un seul portefeuille crypto, capital réel maximal de 500 €, passage en réel soumis à validation explicite.  
**Statut :** plan de préparation ; aucun lancement réel autorisé par ce document.

**Référentiel détaillé G0/G1 :** [Checklist complète d’acceptation G0/G1](CHECKLIST-G0-G1-PILOTE-REEL.md). Cette roadmap reste la vue synthétique du calendrier et des décisions ; la checklist est la référence opérationnelle pour les prérequis, contrôles, preuves et critères PASS/BLOCKED. Les seuils qui y sont marqués comme propositions doivent être ratifiés explicitement avant la décision finale.

## 1. Décision de principe

Le choix de stratégie ne doit pas être dicté par la seule disponibilité du connecteur Binance Demo. Le miroir actuel exécute le portefeuille 2 ATR parce que sa source est actuellement câblée sur trend-opti-paper.json ; c'est un choix technique de test, pas une décision de conserver la variante 2 ATR au lancement.

Le candidat final sera choisi entre :
- **Trend Opti 2 ATR / 2 ATR** : stop initial 2 ATR en 4H et 2 ATR en 1H ;
- **Trend Opti 1,5 ATR / 1,5 ATR** : stop initial 1,5 ATR en 4H et 1,5 ATR en 1H.

La préférence de l'utilisateur est de privilégier la stratégie offrant la meilleure rentabilité nette, même si son drawdown est un peu plus élevé. La règle retenue est donc :

1. Comparer les résultats historiques déjà calculés sur sept ans, sans relancer le backtest si les rapports existants suffisent.
2. Comparer les variantes sur un périmètre, un capital, un sizing, des frais, du slippage et du funding comparables.
3. Privilégier la rentabilité nette hors échantillon et en walk-forward, y compris dans le scénario de coûts doublés.
4. Accepter un drawdown un peu plus élevé seulement s'il reste dans les limites de risque explicitement fixées pour le pilote et si le risque de ruine, les besoins de marge et les pertes extrêmes restent acceptables.
5. Ne pas sélectionner une stratégie sur la seule valeur finale du capital, un seul régime de marché ou la période complète ayant servi à la sélection.
6. Si aucune variante ne passe les critères, décision NO-GO ; ne pas choisir artificiellement la moins mauvaise.

Les stratégies déjà backtestées localement, selon l'utilisateur, ne doivent pas être recalculées par défaut. La gate G1 consiste d'abord à retrouver, relire et comparer leurs rapports détaillés. Si les rapports ne permettent pas de vérifier une condition essentielle, le blocage doit être signalé explicitement.

## 2. État de départ vérifié le 29 décembre 2026

### 2.1 Simulation papier

Snapshots publics lus dans le dépôt :

| Portefeuille | Réglage ATR | Equity publiée | Rendement publié | Drawdown maximal publié | Trades |
|---|---|---:|---:|---:|---:|
| trend-opti-paper.json | 2 ATR / 2 ATR | 473,8669 USDT | -5,2266 % | 11,8448 % | 6 |
| trend-opti-atr15-paper.json | 1,5 ATR / 1,5 ATR | 472,5155 USDT | -5,4969 % | 12,9992 % | 3 |

Ces snapshots courts ne départagent pas les stratégies : il y a peu de trades et les deux états récents sont négatifs. Le choix doit se fonder sur les rapports historiques détaillés déjà exécutés, les périodes hors échantillon, les coûts et le profil de risque, et non sur ces seuls snapshots.

### 2.2 Binance Demo

Sources vérifiées :
- [Code du miroir d'exécution](../scanner/binance_exec.py)
- [État publié de l'exécution Demo](../data/execution-testnet.json)
- [Dernière exécution du scanner, run 5494](https://github.com/cfr6fpxy8c-svg/TR_opti/actions/runs/52561536608)
- [Configuration de stratégie](../config/strategy.json)

Au run 5494, terminé le 29 décembre 2026 à 16:17 UTC, la chaîne a rapporté « execution-testnet (Paris): ok | open 0 | closed 3 » et la validation JSON est passée. L'état Demo le plus récent lu indique 3 positions clôturées, aucune ouverte, aucune anomalie enregistrée et un rapprochement des positions réussi. Les 3 trades Demo constatés étaient perdants ; ils sont insuffisants pour conclure sur la rentabilité.

Le miroir a exécuté le portefeuille 2 ATR. Le portefeuille 1,5 ATR reste en papier et **n'est pas actuellement la source du miroir Binance Demo**.

Limites observées :
- aucun des trois trades clôturés n'a déclenché effectivement le stop Binance ; le déclenchement du stop doit donc être testé ;
- le code calcule les résultats réels par trade à partir des prix et des commissions, mais le calcul de rReal inspecté ne déduit pas le funding ;
- l'étape de copie Demo dans scanner.yml est configurée continue-on-error, de sorte qu'un échec futur du miroir pourrait ne pas faire échouer le workflow global ;
- la configuration Demo actuelle utilise scale=1, plafond par ordre de 10 000 USDT et levier 5 ; ces paramètres ne conviennent pas comme configuration implicite d'un pilote réel à 500 € ;
- la source du portefeuille est fixée dans le code à trend-opti-paper.json. Le branchement de 1,5 ATR doit être explicite, isolé et vérifié ;
- la configuration du miroir est en partie portée par l'image Cloud Run : une modification de code/configuration peut nécessiter un redéploiement du job.

### 2.3 CI/CD et permissions

- Le workflow scanner run 5494 a terminé avec succès le 29 décembre. La copie Demo et la validation des données y sont déclarées réussies.
- Les workflows tests ont terminé avec succès sur les commits documentaires consultés le 29 décembre ; le dernier workflow security consulté a réussi le 28 décembre. Ces succès ne remplacent pas une validation finale du commit qui portera le chemin d'exécution réel.
- Le workflow scanner attribue actuellement contents: write et id-token: write au job scan. Le commentaire du fichier indique que l'écriture Git est utilisée par une étape CARM précise, mais les permissions s'appliquent au niveau du job. La réduction de privilège doit être examinée avant le réel.
- L'étape d'exécution Demo utilise continue-on-error. Pour le lancement réel, l'erreur de l'exécuteur, un état absent, une position non rapprochée ou un stop non confirmé devront bloquer toute nouvelle entrée.
- La protection de branche main et les règles d'approbation n'ont pas pu être confirmées par l'intégration GitHub ; elles doivent être vérifiées dans les paramètres du dépôt.

## 3. Enveloppe proposée pour le pilote

Ces valeurs sont une proposition de garde-fous à valider et à implémenter ; elles ne sont pas la configuration actuellement active.

| Paramètre | Proposition initiale |
|---|---:|
| Capital réel maximal affecté | 500 € |
| Risque planifié par entrée 4H | 0,5 % du capital courant, soit 2,50 € sur 500 € |
| Risque planifié par renfort 1H | 0,25 %, soit 1,25 € sur 500 € |
| Risque initial agrégé des positions ouvertes | Maximum 1,5 %, soit 7,50 € sur 500 € |
| Stop de perte quotidien | 2 %, soit 10 € sur 500 € |
| Seuil d'arrêt global du pilote | Perte cumulée de 10 % du capital de départ, soit 50 € |
| Exposition brute agrégée | Plafond initial proposé : 1,0 fois le capital affecté |
| Levier | Aucun levier supplémentaire par défaut ; cible initiale 1x |
| Marge | Isolée si elle peut être configurée et vérifiée côté échange |
| Réapprovisionnement | Aucun ajout automatique de capital |

Le capital de 500 € sera converti en montant USDT de référence au démarrage. Le dimensionnement devra prendre en compte le taux de conversion retenu, les pas de quantité/prix, la quantité minimale, le notional minimal et les frais. Le scale final ne doit pas être fixé aveuglément à 0,25 : il doit être calculé et vérifié contre le risque monétaire réellement pris par chaque ordre. Si le minimum Binance impose un risque ou un notional supérieur au plafond autorisé, le trade doit être ignoré.

Le seuil -50 € est un coupe-circuit opérationnel, pas une garantie que la perte maximale ne pourra jamais le dépasser. Un gap, une panne ou un slippage important peut créer une perte supérieure. Au déclenchement du coupe-circuit : aucune nouvelle entrée, fermeture des positions selon une procédure testée, vérification que le compte est flat, puis arrêt jusqu'à revue humaine.

## 4. Gates et calendrier

Les dates sont des cibles de travail. Une gate n'est verte que si la preuve de réussite est enregistrée. Le calendrier ne permet jamais de contourner une gate.

### G0 — Candidat et critères de sélection (29–31 décembre)

**Checklist de référence :** [critères détaillés G0/G1](CHECKLIST-G0-G1-PILOTE-REEL.md) — traçabilité des rapports, intégrité des backtests, frais/slippage/funding, indépendance OOS, métriques et décision formelle.

**Objectif :** confirmer la façon de départager 2 ATR et 1,5 ATR.

Travaux :
- retrouver les rapports existants des backtests sur sept ans pour les deux variantes ;
- vérifier la période, le capital initial, le sizing, les coûts et le financement utilisés ;
- distinguer entraînement/sélection, validation, walk-forward et périodes hors échantillon ;
- comparer rendement net/CAGR, espérance nette, profit factor, drawdown, Sharpe/Sortino, stabilité par actif/régime et comportement sous coûts doublés ;
- fixer avant la décision le plafond de risque accepté pour le pilote.

**Gate PASS :** rapports existants consultés, comparaison équitable et critères de choix écrits.  
**Gate BLOCKED :** rapport détaillé absent, métriques non comparables, absence de validation hors échantillon ou frais/funding manquants.

### G1 — Sizing du compte de 500 € (2–5 janvier)

**Checklist de référence :** [critères détaillés G0/G1](CHECKLIST-G0-G1-PILOTE-REEL.md) — calcul de taille après arrondis et coûts, filtres Binance, risque/exposition agrégés, coupe-circuits, cas limites et preuves de validation.

**Objectif :** traduire le risque de la stratégie gagnante en quantités d'ordre réellement compatibles avec 500 €.

Travaux :
- convertir le budget en USDT au moment du transfert ;
- calculer quantités, notional, marge et risque au stop pour chaque actif autorisé ;
- fixer les limites d'exposition brute, de risque agrégé, de levier et les conditions de refus d'un ordre ;
- vérifier le traitement des symboles, la précision des quantités et prix, les quantités minimales et les positions corrélées ;
- confirmer que les limites proposées ont été reflétées dans les résultats existants ou documenter la validation nécessaire si le sizing change le profil de la stratégie.

**Gate PASS :** feuille de sizing reproductible ; aucun exemple ne dépasse les plafonds.  
**Gate BLOCKED :** dépendance à des valeurs implicites, minimum d'ordre incompatible ou risque agrégé impossible à calculer.

### G2 — Brancher le candidat choisi à Binance Demo (6–10 janvier)

**Objectif :** tester exactement la stratégie qui serait candidate au réel.

Travaux :
- si 1,5 ATR est sélectionnée, modifier le branchement Demo pour lire trend-opti-atr15-paper.json, et non le portefeuille 2 ATR ;
- garder les états d'exécution distincts et les IDs clients identifiants la stratégie afin d'éviter les collisions ;
- ne jamais exécuter simultanément les deux variantes sur le même compte Demo ;
- conserver le mode Demo restreint à demo-fapi.binance.com et s'assurer que le chemin réel demeure impossible dans cet exécuteur ;
- mettre à jour et redéployer l'image Cloud Run si requis, puis vérifier le code et la configuration réellement embarqués.

**Gate PASS :** le nom, les paramètres ATR, les positions et les stops du miroir correspondent à la variante choisie ; état indépendant et rapprochement réussi.  
**Gate BLOCKED :** source ambiguë, état partagé entre variantes, code/image non vérifiés ou échec de réconciliation.

### G3 — Scénarios de cycle de vie des ordres en Demo (11–14 janvier)

**Objectif :** démontrer le comportement sur les erreurs, pas seulement sur les cas normaux.

Scénarios requis :
- entrée au marché, fill confirmé et stop reduceOnly visible côté Binance ;
- déclenchement réel d'un stop sur Demo, puis confirmation d'une position nulle ;
- refus d'un stop après une entrée, fermeture de secours et confirmation qu'aucune position non protégée ne subsiste ;
- timeout après acceptation de l'ordre par l'échange, puis relance sans doublon ;
- stop disparu, état Binance inattendu, mode hedge, quantité invalide ou marge insuffisante ;
- arrêt manuel, sortie simulée et rapprochement final ;
- job Cloud Run/GCP en échec, timeout ou absence de résultat.

**Gate PASS :** preuves enregistrées pour chaque scénario, aucun ordre dupliqué, aucune position non protégée persistante, aucune divergence inexpliquée.  
**Gate BLOCKED :** un seul scénario critique reste non traité.

### G4 — PnL net, commissions et funding (14–17 janvier)

**Objectif :** rendre le résultat d'exécution comparable au résultat simulé.

Travaux :
- inclure les commissions réelles et tous les paiements de funding dans le PnL net et dans les métriques de comparaison ;
- rapprocher les fills, les commissions, les prix de sortie, les frais de funding et les délais ;
- conserver les données localement et dans les fichiers de suivi autorisés afin de ne pas dépendre exclusivement de la fenêtre d'historique de l'API ;
- vérifier le spread, le slippage observé, les coûts d'entrée/sortie, les exécutions estimées et les erreurs de valorisation ;
- documenter les écarts entre simulation et Demo.

**Gate PASS :** calcul par trade et agrégat réconciliables avec les données de l'échange, funding inclus.  
**Gate BLOCKED :** coût manquant, PnL estimé non identifié ou écart non expliqué.

### G5 — Repo, CI/CD, GCP et séparation réel/Demo (18–22 janvier)

**Objectif :** prouver qu'un changement de code ne peut pas activer le réel accidentellement.

Travaux :
- exiger le succès des tests unitaires, tests d'intégration, tests de sécurité et validation des données pour le commit candidat ;
- vérifier la protection de main, les approbations requises et les permissions minimales ;
- réduire les permissions GitHub du job scan ; isoler les tâches qui ont besoin d'écrire dans GitHub ou d'obtenir un jeton OIDC ;
- ne pas permettre à un échec du miroir ou une sortie manquante de passer comme si l'exécution était saine ;
- garder secrets Demo et secrets réel distincts, sans jamais les écrire dans Git ;
- préparer un exécuteur réel séparé, ou une séparation démontrée aussi forte, avec état propre, credentials dédiés, retraits interdits et seules permissions de trading nécessaires ;
- ajouter une activation manuelle explicite et une approbation humaine avant toute exécution réelle ;
- confirmer que les alertes et le coupe-circuit arrêtent les nouvelles entrées en cas d'erreur, de données périmées, de position non rapprochée ou de stop absent.

**Gate PASS :** revue des permissions, tests verts sur le commit candidat, secrets séparés, chemin réel absent du mode Demo, et procédure d'approbation documentée.  
**Gate BLOCKED :** protections de dépôt inconnues, permissions trop larges, clé partagée, ou bascule réel/Demo possible par simple réglage accidentel.

### G6 — Répétition prospective du candidat final (22–28 janvier)

**Objectif :** vérifier la version finale sans modifier ses règles pendant l'observation.

Travaux :
- faire tourner le candidat sélectionné en Demo pendant au moins sept jours calendaires après les changements de branchement et de sizing ;
- vérifier quotidiennement la fraîcheur des données, l'état des positions, les stops, les ordres ouverts, les frais, le funding et les écarts d'exécution ;
- compléter les scénarios de G3 si aucun signal naturel ne les a exercés ;
- ne pas imposer arbitrairement un nombre minimal de trades si le timeframe 4H/1H n'en produit pas assez ; utiliser des scénarios contrôlés en Demo pour les cas d'exécution et le rapport de sept ans pour l'évidence statistique ;
- geler le commit et les paramètres durant cette fenêtre, hors correctif critique suivi d'une nouvelle période de validation.

**Gate PASS :** sept jours de répétition sans anomalie critique ou divergence inexpliquée, avec tous les scénarios de cycle de vie couverts.  
**Gate BLOCKED :** changements de version non évalués, données périmées, erreurs récurrentes, ordres orphelins ou trade non protégé.

### G7 — Décision GO / NO-GO (29 janvier)

**GO seulement si toutes les conditions sont vraies :**
- G0 à G6 sont PASS ;
- la stratégie choisie est la meilleure selon les règles de sélection nettes définies en G0, avec un risque accepté ;
- le sizing exact pour 500 € et ses limites ont été vérifiés ;
- les frais et le funding sont inclus ;
- le stop, la fermeture de secours, les timeouts, la réconciliation et le coupe-circuit ont été testés ;
- le code, l'image Cloud Run, la configuration, les secrets et les permissions correspondent à la version approuvée ;
- l'utilisateur donne une confirmation explicite pour le démarrage réel.

**NO-GO** si une gate critique reste bloquée. La date n'est pas une raison suffisante pour prendre un risque.

## 5. Tableau de suivi initial

| Gate | Statut initial au 29/12 | Preuve attendue |
|---|---|---|
| G0 — Sélection 2 ATR / 1,5 ATR | IN PROGRESS | Rapports historiques détaillés et critères écrits |
| G1 — Sizing des 500 € | NOT STARTED | Tableau de risque/notional et limites vérifiées |
| G2 — Branchement du candidat à Demo | PARTIAL | La copie 2 ATR existe ; le branchement 1,5 ATR reste à faire si cette variante est sélectionnée |
| G3 — Cycle de vie complet des ordres | PARTIAL | Les trades Demo normaux existent ; déclenchement réel de stop et scénarios d'échec à vérifier |
| G4 — PnL/frais/funding | BLOCKED | Funding incorporé et réconciliation complète |
| G5 — Sécurité repo/CI/GCP/réel | PARTIAL | CI existe ; protections de branche et chemin réel dédié non confirmés |
| G6 — Répétition finale | NOT STARTED | Sept jours stables et scénarios complets |
| G7 — GO/NO-GO | NOT STARTED | Approbation explicite et toutes les gates PASS |

## 6. Comment mettre à jour la roadmap

À chaque revue :
1. mettre à jour uniquement le statut de la gate concernée ;
2. ajouter le lien vers la preuve réelle (rapport, run CI, état Demo, test ou revue) ;
3. noter le blocage restant, son responsable et la prochaine action ;
4. garder l'historique de la décision précédente ;
5. ne jamais marquer PASS sur la seule base d'un workflow global vert si une étape critique est configurée continue-on-error ;
6. ne lancer aucun backtest, ordre réel, changement de stratégie active, modification de secret ou paramètre de runtime sans l'autorisation distincte requise.

## 7. Références opérationnelles

- [Configuration de stratégie](../config/strategy.json)
- [Exécuteur Binance Demo](../scanner/binance_exec.py)
- [Sécurité réseau et hôtes autorisés](../scanner/network_security.py)
- [État Demo](../data/execution-testnet.json)
- [Portefeuille papier 2 ATR](../data/trend-opti-paper.json)
- [Portefeuille papier 1,5 ATR](../data/trend-opti-atr15-paper.json)
- [Workflow scanner](../.github/workflows/scanner.yml)
- [Workflow tests](../.github/workflows/tests.yml)
- [Workflow sécurité](../.github/workflows/security.yml)
- [Tests de l'exécuteur](../tests/test_binance_exec.py)
- [Tests de l'intégration GCP](../tests/test_gcp_exec.py)

**Règle finale :** cette roadmap prépare un pilote ; elle n'autorise aucun ordre réel. Le capital maximal est 500 €, une seule stratégie sera activée, et le lancement sera refusé si une protection critique manque.
