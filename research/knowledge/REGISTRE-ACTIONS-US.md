# Registre de recherche — Actions US

Dernière mise à jour : 2026-12-27  
Un statut « documenté » ne signifie ni implémentation, ni test réalisé, ni rentabilité.

| ID | Candidat / question | Famille | Univers / timeframe | Statut | Trace principale | Décision / commentaire |
|---|---|---|---|---|---|---|
| US-SPEC-ORB | Opening Range Breakout | Cassure de range d’ouverture | Actions liquides NYSE/Nasdaq ; intraday | DOCUMENTÉ, non implémenté/non backtesté selon la spécification | [Spécification ORB](../../docs/STRATEGIE-ACTIONS-ORB-SPEC.md) | Référence pour dédoublonner les nouvelles idées ; pas une stratégie validée. |
| US-SPEC-REL-STRENGTH | Momentum relatif intraday versus SPY | Force relative cross-sectionnelle | Actions NYSE/Nasdaq ; barres 5 min ; intraday long-only | DOCUMENTÉ, non implémenté/non backtesté selon la spécification | [Spécification momentum relatif](../../docs/STRATEGIE-ACTIONS-US-RELATIVE-STRENGTH-SPEC.md) | Conserver comme comparaison ; ce n’est pas l’ORB. |
| 2026-12-27-US-01 | Réversion intraday après rendements nocturnes / prix d’ouverture élevés | Réversion overnight-to-intraday / microstructure | Actions US ; données intraday ; horizons exacts à figer selon les données et le papier | NEEDS_MORE_EVIDENCE | [Trace de l’alerte du 27/12](../alerts/2026-12-27.md) ; [article Cambridge](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/paying-attention-overnight-returns-and-the-hidden-cost-of-buying-at-the-open/F9AAD159B512C651F09D5D52011D88E0) | La littérature décrite signale des réversions, mais aussi des coûts implicites importants à l’ouverture. Elle ne valide pas les seuils, stops ou cibles de la stratégie TR_opti. Aucune règle finale à tester tant que le lien entre preuve et règle n’est pas renforcé. |

## Règles de tenue du registre

- Ajouter une entrée pour chaque alerte actions US, y compris les alertes « aucune règle suffisamment étayée ».
- Distinguer strictement l’observation publiée, l’extrapolation, et la règle proposée par TR_opti.
- Toute recherche intraday doit traiter l’univers historique point-in-time, les titres radiés, corporate actions, spreads, fills réalistes, suspensions, calendrier et coûts.
- Pas de backtest avant connexion du moteur adapté ; ne pas transférer automatiquement les hypothèses de coûts crypto aux actions.
