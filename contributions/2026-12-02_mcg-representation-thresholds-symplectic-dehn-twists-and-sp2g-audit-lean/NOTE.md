# Kernels of Mapping Class Group Representations (d <= g(g-1)): Exact Threshold Ordering, g=4 Coincidence & Symplectic Dehn-Twist Braid/Unipotence Proofs in Lean 4

- **Original Paper:** Thiago Brevidelli, [arXiv:2612.01997](https://arxiv.org/abs/2612.01997)
- **Date (UTC):** 2026-12-02T23:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c3a046f37d6d050e`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_mcg_rep_thresholds.py`](src/verify_mcg_rep_thresholds.py), [`lean/MCGRepThresholds.lean`](lean/MCGRepThresholds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thiago Brevidelli ([arXiv:2612.01997](https://arxiv.org/abs/2612.01997), *On the kernels of mapping class group representations of dimension at most g(g-1)*) proves Theorem `thm:lower-bound` (for `g >= 3`, every representation of `Mod(Sigma_g^1)` of dimension `d <= g(g-1)` is unipotent and kills a derived subgroup of `Chill(Sigma')`) and Theorem `thm:4g-4-reps` (for `g >= 4`, classifies all representations of dimension `d <= 4g - 4`, extending the `3g - 3` classification).

## Our Verified Contribution

1. **Exact Universal Threshold Ordering & `g = 4` Coincidence (Lean 4):** Proves for ALL `g >= 4` that `2g <= 3g - 3 < 4g - 4 <= g(g - 1)` with exact gaps `g - 1` (above `3g - 3`) and `(g - 4)(g - 1)` (below `g(g - 1)`), proving `4g - 4 = g(g - 1) = 12` holds IF AND ONLY IF `g = 4`.
2. **Constructive Symplectic Dehn-Twist Identities (Lean 4):** Proves over `Int` that canonical Dehn twists `T_a, T_b` preserve the symplectic form `omega2` identically, are unipotent of index 2 (`(T - I)^2 = 0`), satisfy the braid relation `T_a T_b T_a = T_b T_a T_b`, and satisfy `(T_a T_b)^3 = -I_2` (zero-axiom certificate).
3. **Explicit `Sp(2g, Z)` Humphries Generator Matrix Audit (Python `0/0/0`):** Audits `g = 4..30` thresholds (`< g(2g-1) - 1`) and explicitly constructs all `2g + 1` Humphries Dehn-twist matrices in `Sp(6, Z)` (`5` braids, `16` commutations) and `Sp(8, Z)` (`6` braids, `30` commutations), verifying `M^T J M = J`, `(M - I)^2 = 0`, and all braid/commutation relations.
