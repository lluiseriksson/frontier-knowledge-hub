# Sweep #18169 — Poisson Hayashi-Yoshida One-Gap MDP (`arXiv:2612.07201`, Cycle #1497)

- **Date:** 2026-12-08
- **Paper:** *Moderate Deviations and the One-Gap Phenomenon for the Hayashi-Yoshida Estimator under Poisson Sampling*, `arXiv:2612.07201` (`High-Frequency Econometrics / Large & Moderate Deviations (math.PR, q-fin.ST)`)
- **Contribution:** [#16997 — `contributions/2026-12-08_hayashi_yoshida_poisson_one_gap/NOTE.md`](../contributions/2026-12-08_hayashi_yoshida_poisson_one_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18199` | **Lemma ID:** `LEM-2026-12-08-333316856`
- **Verification:** **CLEAN PASS** — python -W error verify_hayashi_yoshida_poisson_one_gap.py -> CHECKS=55/55, OVERALL: ALL PASS; lean -DwarningAsError=true HayashiYoshidaPoissonOneGap.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b7e1b3d67f613776f24ad762de99bf21dadcc0429fc5f274f7651937f078d60b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Inspection-paradox doubling V_P = (4 + 3*rho^2)*sigma1^2*sigma2^2 = 2*V_evenodd at lambda1=lambda2=1
Exact Isserlis-Wick piece sum == overhang integral h_1(t), h_2(t) and Schur overlap operator norm cap 3*g_n(T_n)
Exact Rayleigh-Ritz long-gap 2x2 spectrum kappa_+/2, -kappa_-/2 and MDP crossover beta_n = n^{1/6} balancing beta_n^2 and n^{1/4} beta_n^{1/2}
