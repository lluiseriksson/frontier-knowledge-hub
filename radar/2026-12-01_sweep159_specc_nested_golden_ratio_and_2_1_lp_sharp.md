# Sweep #159 — Soft-Penalized ECC (`SPECC`): Exact Golden-Ratio Nested Threshold $\varphi$, `(2, 1)`-Bicriteria LP Rounding Upgrade & Proof Repairs (`arXiv:2611.41816`)

- **Date:** 2026-12-01
- **Target Paper:** Abhinav Sairam, Srikar Yalam, & Nate Veldt, *"Edge-Colored Clustering with Soft-Penalized Node Deletions"* (`arXiv:2611.41816`, `cs.DS`, `cs.DM`, `cs.SI`).
- **Contribution Folder:** `contributions/2026-12-01_specc_nested_golden_ratio_and_2_1_lp_sharp/`
- **Opportunity ID:** `OPP-2026-12-01-182`

## Key Results Verified
1. **Resolving the Paper's Open Question on Nested Approximability (Line 490):** Proved an unconditional golden-ratio lower bound $\varphi = \frac{1+\sqrt{5}}{2} \approx 1.618034$ for EVERY nested `SPECC` algorithm (even with unlimited compute!) on a 2-vertex, 3-edge, 2-color gadget; proved the **Join-Feasibility Closure Lemma** ($(E_1 \cup E_2, V_1 \cap V_2)$ always feasible), yielding exact tight matching $t = 2$ nested $\varphi$-approximation, exact $t = 3$ deterministic nested $2$-approximation (tight at `(1,2,3)`), and randomized-shift Prefix-Join expected $e \approx 2.718 < 3$ for all $t$.
2. **`(2, 1)`-Bicriteria Upgrade of Algorithm 1 & Hybrid `2 - max(2/k, theta)`:** Keeping $+y_v$ in Obs 2(a) slashes Algorithm 1's node-deletion factor from `2` to `1` (`2*LP_E + 1*LP_V = (2 - theta)*OPT_LP`), strictly beating Algorithm 2 (`2 - 2/k`) whenever $\theta > 2/k$ (exact piecewise-constant integration at $k=5, \theta=5/6$: `7/6 = 1.167` vs `8/5 = 1.600`).
3. **Four Proof Repairs & Live Exact Algorithm 4 Cert:** Repaired Observation 1's false length-4 path claim via the **Discrete Color-Transition Lemma** (0-axiom Lean proof), fixed Thm 3 line 310 (`+1/2` error), Thm 2 (`x_v/y_v`), and Thm 6 line 584 (`w_b` factor); verified live exact-$\mathbb{Q}$ Alg 4 across 6 thresholds + tight ratio `3/1`.

## Verification Artifacts
- Python verifier (`python -W error`, zero-float): `verify_specc_nested_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `61f52447112bb16696f3b569aa9c0e7cb7c2c764012cb396e1eefb4197afb5ba`.
- Lean 4.36.0 (`-DwarningAsError=true`): `SPECCNestedSharp.lean` -> `EXIT 0` (`1.12s`), `8/8` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`4/8` 0-axiom + `1/8` `[propext]`-only).
