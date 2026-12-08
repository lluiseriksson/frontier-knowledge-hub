# Sweep #18163 — Exponential SPDEs L1 Regime (`arXiv:2612.07704`, Cycle #1491)

- **Date:** 2026-12-08
- **Paper:** *Langevin dynamics for weighted exponential models in the L^1 regime*, `arXiv:2612.07704` (`Singular SPDEs / Gaussian Multiplicative Chaos (math.PR)`)
- **Contribution:** [#16991 — `contributions/2026-12-08_exp_spde_l1_subcritical/NOTE.md`](../contributions/2026-12-08_exp_spde_l1_subcritical/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18193` | **Lemma ID:** `LEM-2026-12-08-333316850`
- **Verification:** **CLEAN PASS** — python -W error verify_exp_spde_l1_subcritical.py -> CHECKS=362/362, OVERALL: ALL PASS; lean -DwarningAsError=true ExpSpdeL1Subcritical.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `ca94a45adc4bba5c5f40b616abf326c03f28f24eb13abc89b70f9aac0f5a49ff`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Holder dual window equivalence gamma*(p-1) < 2/p' <=> gamma*p < 2 across subcritical L^1 charges gamma = alpha^2/(4*pi) < 2
Explicit remainder Besov-Orlicz exponent threshold M > 2(p'-2)/(2 - kappa*p') and full Polish Markov state space S = C + L^M(T^2) with delta > 2/M
Small-charge fourth-moment GMC chaos split 3*a^2/(4*pi) < kappa/2 and signed Kato forcing monotonicity (r1-r2)(alpha e^{alpha r1} - alpha e^{alpha r2}) > 0
