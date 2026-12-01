# Sweep #161 — Deterministic Approximate Counting Beyond Bounded Degree: `4.55×`–`14.05×` High-Temp Upgrade, Chebyshev `4 → 3` Extrapolation & `2×` Bipartite Monomer–Dimer BP Radius (`arXiv:2611.41741`)

- **Date:** 2026-12-01
- **Target Paper:** Yitong Yin & Xinyuan Zhang, *"Deterministic Approximate Counting Beyond Bounded Degree"* (`arXiv:2611.41741`, `cs.DS`, `math.PR`).
- **Contribution Folder:** `contributions/2026-12-01_det_counting_unbounded_deg_sharp/`
- **Opportunity ID:** `OPP-2026-12-01-185`

## Key Results Verified
1. **`4.55×`–`14.05×` High-Temp Threshold Upgrade (`Lemma 6`) & `9.09×`–`20×` Seed-Radius Gain (`Theorem 1`):** Exact parametric optimization yields $\alpha = 1/22$ (`4.55×`, $r = 1/264$, `9.09×` gain) at the paper's identical $R_* = 2$, $\alpha = 1/10$ (`10×`, $r = 1/120$, `20×` gain) at $R_* = 11/10$, and universal ceiling $\alpha^*(1^+) > 0.14048$ (`14.05×`).
2. **Chebyshev Extrapolation Base Collapse (`Lemma 7`):** Replacing equally spaced nodes (base $4e \approx 10.87$) with Chebyshev nodes (base $3+2\sqrt{2} < 5.83$, $q_{\mathrm{cheb}} < 79/100$) collapses the stage-degree ratio from $4^{N-i}$ to $3^{N-i}$ (`(4/3)^{N-1}` degree reduction).
3. **`2×` Bipartite Monomer–Dimer BP Convergence Radius (`lambda < 1/2 → lambda < 1`) & Formalized Core Engines:** Alternating-path nonnegativity $r_v \in [0, \lambda]$ (40 bipartite graphs, `645` edge checks) upgrades the maximum principle to $1/(1+\lambda) \le x_v/p_{G,v} \le 1+\lambda \implies |\delta_{G,v}| \le \lambda < 1$ for all $\lambda < 1$ (minimal non-bipartite witness $C_3$: $r_v(2) = -8/21$), plus Lean proofs of Prop 4 `Compress` orthogonality, Lemma 5 power-error induction, and Lemma 10 contraction.

## Verification Artifacts
- Python verifier (`python -W error`, zero-float): `verify_det_counting_unbounded_deg_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `cfa2437d514a5d7fc477dac3b474ad558459f63b778d13de4b811bae94566f2d`.
- Lean 4.36.0 (`-DwarningAsError=true`): `DetCountingUnboundedDegSharp.lean` -> `EXIT 0`, `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1/7` 0-axiom).
