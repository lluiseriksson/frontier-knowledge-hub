# Cycle #2015 — AI Efficient Market Hypothesis: Ensemble Arbitrage & Model Monoculture (`arXiv:2612.11677`)

- **Paper:** Surbhi Goel, Meena Jagadeesan, Michael Kearns, Sophia Pi, Aaron Roth, *The AI Efficient Market Hypothesis: Ensemble Arbitrage and Model Monoculture*, [`arXiv:2612.11677`](https://arxiv.org/abs/2612.11677) (`cs.AI`, `cs.LG`, `econ.TH`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_aiemh_ensemble_arbitrage_monoculture.py`](./verify_aiemh_ensemble_arbitrage_monoculture.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/AiemhEnsembleArbitrageMonoculture.lean`](./lean/AiemhEnsembleArbitrageMonoculture.lean)

## Verified Core Results
1. **Unanimous-Correction vs. Weighted-Plurality Dominance (`prop:unanimous-plurality`) & Error Concentration (`thm:voting-emh`, `cor:voting-shared`):** Any unanimous correction over affordable model group $G$ embeds into weighted plurality votes ($\Delta_{\mathrm{UC}}(B) \le \Delta_{\mathrm{WP}}(B)$), forcing error spread $\Pr(E_\cup) \le 2R(B) - \Pr(E_\cap) + \sum_{h\in G} \delta_h(B)$ and non-universal error concentration $\Pr(E_h \setminus E_\cap) \ge \tfrac{1}{2} \Pr(E_\cup \setminus E_\cap)$ under exact no-arbitrage.
2. **Pairwise Error Rate (`prop:voting-pairwise-conditional`) & $K$-Class Common/Marketwide Hard Core (`thm:multi-core`, `thm:multi-price`):** Under exact unanimous-correction no-arbitrage with $k \ge 3$, $\mathbb{E}_{(h,g)}[\mathrm{err}(h,g)(2 + \mathrm{agree}(h,g))] \ge R(B)$ (so expected pairwise error $\ge R(B)/3$), while generalized-vote no-arbitrage produces a hard core weighting of exact mass $|w| = \frac{K}{K-1}[R(B) - \Delta_{\mathrm{GW}}(B)]$.
