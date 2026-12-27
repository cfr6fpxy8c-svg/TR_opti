# Registre de recherche — Crypto

Dernière mise à jour : 2026-12-27  
Règle de lecture : ce registre suit les idées et questions de recherche ; un statut « documenté » ne signifie ni test réalisé ni rentabilité.

| ID | Candidat / question | Famille | Univers / timeframe | Statut | Trace principale | Décision / commentaire |
|---|---|---|---|---|---|---|
| HIST-CRYPTO-EMA-200-400 | Filtre de tendance BTC par EMA, campagnes historiques mentionnées dans la synthèse | Filtre de tendance / cassure | Crypto ; paramètres et moteurs selon les expériences historiques | Historique partiellement vérifiable | [Synthèse de recherche](../../docs/SYNTHESE-RECHERCHE.md) | La synthèse confirme que la famille EMA a déjà été explorée. Les rapports historiques détaillés ne sont pas tous présents dans le dépôt public ; ne pas supposer que chaque valeur a été testée. |
| PLAN-CRYPTO-EMA-150-175-200 | Ablation du filtre BTC EMA150 / EMA175 / EMA200 | Ablation d’un filtre existant, PAS une nouvelle stratégie | Moteur `trend4h`, bougies 4H selon le protocole à vérifier ; actifs BTC, ETH, XRP, BNB, SOL | DOCUMENTÉ_NON_TESTÉ — en attente du moteur de backtest | [Protocole dans la synthèse](../../docs/SYNTHESE-RECHERCHE.md) ; [alerte du 27/12](../alerts/2026-12-27.md) | Déjà présent dans la synthèse au 27/12. Ne pas reproposer comme « nouvelle stratégie du jour ». Le résultat n’est pas calculé. Vérifier séparément `trend4h` (EMA200 de référence décrite dans l’alerte) et `trend_opti` (EMA300 indiqué dans la synthèse). |
| 2026-12-20-CRYPTO-01 | Compression de volatilité 5 min, cassure et filtre de régime 1 h | Expansion de volatilité / breakout multi-timeframe | BTC/USDT perpétuel ; signal 5 min, filtre 1 h | DOCUMENTÉ_NON_TESTÉ | [Fiche du 20/12](../proposals/strategie-2026-12-20-ensemble-tendance-crypto-daily.md) | Hypothèse expérimentale ; la fiche précise qu’aucun backtest n’a été exécuté. L’EMA200 n’est qu’un filtre dans cette hypothèse, non la preuve de l’avantage. |
| 2026-12-27-CRYPTO-01 | Vérifier si le filtre BTC bloque trop de signaux d’altcoins | Ablation du filtre EMA | `trend4h`, 4H selon l’alerte | DOUBLON / APPROFONDISSEMENT DÉJÀ DOCUMENTÉ | [Trace de l’alerte](../alerts/2026-12-27.md) ; [protocole existant](../../docs/SYNTHESE-RECHERCHE.md) | L’alerte a répété le protocole existant. Ne pas compter cet ID comme découverte distincte. À garder comme test en backlog jusqu’au branchement du moteur ; résultats et comparaison hors échantillon à venir. |

## Règles de tenue du registre

- Ajouter une entrée pour chaque alerte crypto, même si la décision est « aucun candidat nouveau » ou « approfondissement/doublon ».
- Ne jamais transformer une variation d’EMA ou de seuil en nouvelle famille.
- Avant tout test futur, enregistrer avant les résultats les valeurs candidates, métriques, témoins, période hors échantillon et critères de décision.
- La recherche actuelle n’autorise aucun backtest avant connexion fiable du moteur ; aucun résultat ne doit être inventé.
