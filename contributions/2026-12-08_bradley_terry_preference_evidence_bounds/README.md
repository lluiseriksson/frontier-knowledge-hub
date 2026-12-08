# Cycle #2050 — AI Safety Assurance Amplification & Bradley–Terry Pairwise Odds (`arXiv:2612.11547`)

- **Paper:** Zachary Robertson, *AI Safety: How Would We Know? Optimization, Evidence, and Assurance*, [`arXiv:2612.11547`](https://arxiv.org/abs/2612.11547) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_bradley_terry_preference_evidence_bounds.py`](./verify_bradley_terry_preference_evidence_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/BradleyTerryPreferenceEvidenceBounds.lean`](./lean/BradleyTerryPreferenceEvidenceBounds.lean)

## Verified Core Results
1. **Assurance Failure-Detection Amplification (`reader.tex`):** Exact rational checks that for any single-trial detection probability $p \in (0, 1)$, multi-trial detection probability $1 - (1 - p)^N$ increases monotonically in $N$, remains strictly within $(0, 1]$, and vanishes at $p = 0$.
2. **Bradley–Terry Pairwise Preference Conservation (`reader.tex`):** Exact positive-weight verification of $\Pr(x \succ z) = \frac{u_x}{u_x + u_z}$ satisfying $\Pr(x \succ z) + \Pr(z \succ x) = 1$, exact tie symmetry $\Pr(x \succ x) = 1/2$, and stochastic transitivity $u_x \ge u_y \ge u_z \implies \Pr(x \succ z) \ge 1/2$.
