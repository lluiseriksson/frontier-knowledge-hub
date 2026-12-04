# HypOC: Hypothetical Output Conditioned Prompting for Ranking-Based Classification: Constructive Lean 4 Universal Linear-vs-Pairwise Class-Ranking Savings proving for any label set of size `K >= 3`, linear per-class scoring `K` strictly beats ordered pairwise prompting `K * (K - 1)`

- **Original Paper:** Benoît Ronval, Pierre Dupont, Siegfried Nijssen, [arXiv:2612.05954](https://arxiv.org/abs/2612.05954)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`18ff63cba6ec7594`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hypoc_rank_cls.py`](src/verify_hypoc_rank_cls.py), [`lean/HypocRankCls.lean`](lean/HypocRankCls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benoît Ronval, Pierre Dupont, Siegfried Nijssen ([arXiv:2612.05954](https://arxiv.org/abs/2612.05954), *HypOC: Hypothetical Output Conditioned Prompting for Ranking-Based Classification*) study HypOC: Hypothetical Output Conditioned Prompting for Ranking-Based Classification.

## Our Verified Contribution

1. **Universal Linear-vs-Pairwise Class-Ranking Savings proving for any label set of size `K >= 3`, linear per-class scoring `K` strictly beats ordered pairwise prompting `K * (K - 1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HypOC Ranking-Based Classification Linear vs Pairwise Prompting Bound) (Python `0/0/0`, `18ff63cba6ec7594`):** exact-Q/integer verification.
