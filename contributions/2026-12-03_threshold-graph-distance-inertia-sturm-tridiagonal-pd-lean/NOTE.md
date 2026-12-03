# Distance Matrix Inertia of Threshold Graphs: Constructive Lean 4 Exact Integer Sturm Principal-Minor Recurrence, h=1 PD Criterion & All-h Sharp Upper-Bound Family

- **Original Paper:** Dionatan R. Schmidt & Fernando C. Tura, [arXiv:2612.02794](https://arxiv.org/abs/2612.02794)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`879492f0543e1aad`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_threshold_distance_inertia.py`](src/verify_threshold_distance_inertia.py), [`lean/ThresholdDistanceInertia.lean`](lean/ThresholdDistanceInertia.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dionatan R. Schmidt and Fernando C. Tura ([arXiv:2612.02794](https://arxiv.org/abs/2612.02794), *The inertia of the distance matrix of threshold graphs*) prove that the positive distance inertia `n_+(D)` of a connected threshold graph `0^{t_1}1^{s_1}...0^{t_h}1^{s_h}` is at most `h + 1`, attained iff the order-`2h` symmetric tridiagonal matrix `T` with diagonal `(t_1 - 2, s_1, ..., t_h, s_h - 2)` and off-diagonal `sqrt(2)` is positive definite, via an `O(h)` congruence reduction.

## Our Verified Contribution

1. **Exact Integer Sturm Principal Minors (`(sqrt 2)^2 = 2`), `h = 1` Sylvester Criterion & Universal All-`h` Sharp Family (Lean 4 `3/3`, `0 Classical.choice`):** Exploiting that the off-diagonal squares to the exact integer `2`, proves constructively: (a) exact `h = 1` Sylvester PD criterion forcing `t_1 >= 3`, `s_1 >= 3`, and `(t_1 - 2)(s_1 - 2) >= 3`; (b) exact Sturm 3-term growth step `Delta_k = d_k Delta_{k-1} - 2 Delta_{k-2} > Delta_{k-1}` whenever `d_k >= 3`; and (c) **universal all-`h` sharp attainment theorem**: whenever every diagonal entry satisfies `d_k >= 3` (`t_1 >= 5, s_h >= 5, t_i, s_i >= 3`), ALL `2h` integer Sturm minors are strictly positive and strictly increasing (`T > 0`), attaining the sharp upper bound `n_+(D) = h + 1` for EVERY `h >= 1`!
2. **Exact Rational Distance-Matrix Congruence & `O(h)` `LDL^T` Pivot Audit (Python `0/0/0`):** Computes exact distance matrices `D` and exact rational Sylvester inertia `(n_+, n_0, n_-)` across `8` threshold graphs (`h = 1, 2, 3`), confirming `n_+(D) == h + 1 iff T > 0` and exact `prod p_j == Delta_k`.
