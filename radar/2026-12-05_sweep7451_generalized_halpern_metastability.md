# Sweep #7451 — Rates of metastability for a generalization of the Halpern iteration (`arXiv:2611.27798`, Cycle #539)

- **Date:** 2026-12-05
- **Paper:** *Rates of metastability for a generalization of the Halpern iteration*, `arXiv:2611.27798` (`math.OC`)
- **Contribution:** [#7189 — `contributions/2026-12-05_generalized_halpern_metastability/NOTE.md`](../contributions/2026-12-05_generalized_halpern_metastability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7476` | **Lemma ID:** `LEM-2026-12-05-333315899`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `3ab2500a016e45ca85fa29067dce197dd7b7f29a9bdd19055980e19e9c9033fa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Built zero-float Fraction Q^2 Hilbert & exact Browder-resolvent simulator (656 exact checks across 50 generalized and inexact Halpern iterations) verifying Lems 2.5, 3.1, 4.1-4.7 and all Thm 4.1 denominator cancellations.
Audited main.tex (1,182 lines), confirming every quantitative constant (k_0 = 192*Kp*(Kp+2)*(k+1)^2 - 1, 1/(48(k+1)^2) + 1/(48(k+1)^2) = 1/(24(k+1)^2), Theta_K, P+1) and logging minor notation reuse on lines 135 & 922.
Proved 20 constructive zero-axiom Lean 4.36.0 theorems (0 sorry, 0 Classical.choice, 0 Quot.sound) bringing cumulative total to 9,740.
