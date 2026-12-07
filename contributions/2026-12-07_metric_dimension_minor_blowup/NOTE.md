# Cycle 1419 — Exponential Metric Dimension Blow-up Under Edge Contraction

- **arXiv ID**: `2612.06504` (`math.CO`)
- **Authors**: Nadia Benakli, S. R. Kingan, David Martinez
- **Title**: *Metric Dimension and Minors of Graphs*

## Key Mathematical Structure
1. **Diameter-2 Construction `R_k` (`newlemma1`)**: On `|V(R_k)| = 2^{k+1} + k + 1` vertices and `|E(R_k)| = (k + 4)2^k + k - 3` edges (`k \ge 3`), both `R_k` and the contraction `R_k / e` (`e = v_1 v_2`) satisfy `\operatorname{diam}(R_k) = \operatorname{diam}(R_k / e) = 2`.
2. **Linear Upper Bound vs Exponential Twin Lower Bound (`newlemma2`)**: In `R_k`, `L = \{\ell_1, \dots, \ell_k, v_1, v_2\}` forms a locating set so `\mu(R_k) \le k + 2` (in fact `k + 2`), whereas contracting `v_1 v_2` makes every `{a_S, b_S}` (`\emptyset \neq S \subseteq \{1,\dots,k\}`) a pair of twins in `R_k / e`, forcing `\mu(R_k / e) \ge 2^k - 1` (`= 2^k + k - 1`).
3. **Exponential Contraction Gap**: Contracting a single edge yields `\mu(R_k / e) - \mu(R_k) \ge 2^k - k - 3` despite preserving diameter `2`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (exact shortest-path APSP verification of `R_3`, `R_3/e`, `diam = 2`, resolving distances, twin pairs, zero float): [verify_metric_dimension_minor_blowup.py](verify_metric_dimension_minor_blowup.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [MetricDimensionMinorBlowup.lean](lean/MetricDimensionMinorBlowup.lean)
