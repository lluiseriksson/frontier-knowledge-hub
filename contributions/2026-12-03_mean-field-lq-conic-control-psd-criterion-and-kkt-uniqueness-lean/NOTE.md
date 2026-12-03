# Mean-Field Linear-Quadratic Control with Conic Input Constraints: Constructive Lean 4 Exact PSD Criterion (Q >= 0, Q+Qbar >= 0) & KKT Quadratic Excess Uniqueness

- **Original Paper:** Juan Li, Xun Li, Yanwei Li & Sheng Luo, [arXiv:2612.01600](https://arxiv.org/abs/2612.01600)
- **Date (UTC):** 2026-12-03T03:40:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`268bdb8522988a4e`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_mean_field_lq_conic.py`](src/verify_mean_field_lq_conic.py), [`lean/MeanFieldLQConic.lean`](lean/MeanFieldLQConic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juan Li, Xun Li, Yanwei Li, and Sheng Luo ([arXiv:2612.01600](https://arxiv.org/abs/2612.01600), *Mean-Field Linear-Quadratic Control with Input Constraints*) analyze scalar mean-field LQ optimal control with controls constrained to a closed convex cone via an auxiliary expectation-fixed constrained problem sharing the same optimal control.

## Our Verified Contribution

1. **Exact Mean-Field LQ Orthogonal PSD Criterion & Conic KKT Quadratic-Excess Uniqueness (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) exact mean-field orthogonal cost decomposition `Q E[x^2] + Qbar (E[x])^2 = (Q + Qbar)(E[x])^2 + Q Var(x)`; (b) **exact necessary and sufficient PSD criterion**: `Q (ex^2 + var) + Qbar ex^2 >= 0` for ALL `ex` and ALL `var >= 0` **if and only if `Q >= 0 and Q + Qbar >= 0`** (allowing negative `Qbar` whenever `Q + Qbar >= 0`!); (c) exact conic KKT quadratic-excess identity on `K = {v >= 0}`: `J2(v) - J2(u*) = 2(R u* + p)(v - u*) + R(v - u*)^2 >= R(v - u*)^2`; and (d) strict uniqueness of the conic KKT optimal control `u*` whenever `R > 0`.
2. **Exact Mean-Field PSD & 100-Check Conic KKT Audit (Python `0/0/0`):** Audits `16` mean-field weight/sample pairs (including negative `Qbar` and explicit negative-cost witnesses when either condition fails) plus `100` conic KKT optimality checks.
