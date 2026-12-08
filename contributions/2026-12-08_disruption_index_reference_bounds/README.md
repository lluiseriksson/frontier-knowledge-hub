# Cycle #2066 — Disruption Index `CD_t` Bounds & Reference-Normalized Denominator (`arXiv:2612.11597`)

- **Paper:** Vincent Holst, Andres Algaba, Floriano Tori, Sylvia Wenmackers, Vincent Ginis, *The disruption index measures reference counts, not breakthroughs*, [`arXiv:2612.11597`](https://arxiv.org/abs/2612.11597) (`cs.DL`, `cs.SI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_disruption_index_reference_bounds.py`](./verify_disruption_index_reference_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/DisruptionIndexReferenceBounds.lean`](./lean/DisruptionIndexReferenceBounds.lean)

## Verified Core Results
1. **Disruption Index Interval & Reference Dilution (`eq: cd_t`):** Exact verification that `CD_t = (N_F - N_B) / (N_F + N_B + N_R) in [-1, 1]`, with `|CD_t|` strictly diluted as non-citing reference follower count `N_R` grows for fixed `(N_F, N_B)`.
2. **Paper/Field-Normalized `N_R` & `mCD_t` Bounds (`eq:paper_norm`):** Exact checks on `N_R^{(norm)} = max(N_R - k_ref, 0)` nonnegativity and monotonicity plus `mCD_t = (N_F + N_B) CD_t` magnitude bounds.
