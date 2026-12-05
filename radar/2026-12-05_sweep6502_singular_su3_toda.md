# Sweep #6502 — Degree Counting for Singular SU(3) Toda Systems (`arXiv:2611.40595`, Cycle #470)

- **Date:** 2026-12-05
- **Paper:** *Degree counting for singular SU(3) Toda systems*, `arXiv:2611.40595` (`math.AP / math.DG`)
- **Contribution:** [#6289 — `contributions/2026-12-05_singular_su3_toda/NOTE.md`](../contributions/2026-12-05_singular_su3_toda/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6527` | **Lemma ID:** `LEM-2026-12-05-333315830`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `76d338cc815b77800c1123d1a556c1cc2410e5b59431da86e14977268e913806`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified S_3 Weyl orbit generation of all 6 initial mass pairs on s^2-st+t^2=As+Bt, D_6 Vieta reflection closure R_1, R_2, Jensen filter {(0,0),(A,0),(A+B,B)}, and A=B=2 anomaly (1,(3+sqrt(13))/2) in (3,4).
Verified P_{a+1,b+1}(x,y) = (1-x)(1-y)(1-xy) Q_{a,b}(x,y) across 36 integer pairs, Q_{a,b}(1,1) = (a+1)(b+1)(a+b+2)/2, Chen-Lin scalar boundary match, and d_{k,l} >= 1 for chi <= 0.
Evaluated torus fractional jump series proving d^{reg}=1 vs exact degree -2 at (5/4,5/4,7/3,7/3), (7/4,7/4,3,3), and (11/4,11/4,6,6) alongside 20 zero-axiom Lean 4.36.0 theorems.
