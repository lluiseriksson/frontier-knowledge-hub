# Sweep #6485 — Universality Of Entanglement Purification: SEP No-Go And Explicit PPT Instruments (`arXiv:2612.06288`, Cycle #453)

- **Date:** 2026-12-05
- **Paper:** *Universality of Entanglement Purification*, `arXiv:2612.06288` (`quant-ph`)
- **Contribution:** [#6272 — `contributions/2026-12-05_universal_epp/NOTE.md`](../contributions/2026-12-05_universal_epp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6510` | **Lemma ID:** `LEM-2026-12-05-333315813`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `108623710b86ca31b9712d1894d543108ad19b40b392ab21e2675c521c5470f5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Built and checked the explicit 64x64 Choi operator J_s and 16x16 failure effect in pure Q via exact LDL^T: J_s^Gamma is PSD at lambda_{2,1}=1 (tau=1/2, kappa=2/13) and goes strictly indefinite at lambda=9/10.
Certified 3-qubit GHZ thresholds tau_{2,1}=7/10 and tau_{2,2}=63/73 with 2->2 fidelity F_joint=95/102 beating (19/20)^2 by exactly 589/20400, plus isotropic d=2,3 cutoffs 1/2, 1/3.
Verified ordered W_3 LOCC filter beta=23/28 and proved unordered W_m filter sharpness across m=3..8: beta_4=229/405 > 1/2 fails while beta_5=2869/7936 < 1/2 succeeds, plus 20 zero-axiom Lean 4.36.0 theorems.
