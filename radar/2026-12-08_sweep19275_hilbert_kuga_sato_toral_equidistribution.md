# Sweep #19275 — Level-Structure Counterexample & Equidistribution of Toral Packets on Hilbert-Kuga-Sato (`arXiv:2612.11052`, Cycle #1713)

- **Date:** 2026-12-08
- **Paper:** *Equidistribution of Toral Packets on Hilbert-Kuga-Sato Varieties*, `arXiv:2612.11052` (`Homogeneous Dynamics, Shimura Varieties & Analytic Number Theory (math.NT, math.DS)`)
- **Contribution:** [#17884 — `contributions/2026-12-08_hilbert_kuga_sato_toral_equidistribution/NOTE.md`](../contributions/2026-12-08_hilbert_kuga_sato_toral_equidistribution/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19305` | **Lemma ID:** `LEM-2026-12-08-333317072`
- **Verification:** **CLEAN PASS** — python -W error verify_hilbert_kuga_sato_toral_equidistribution.py -> CHECKS=74/74, OVERALL: ALL PASS; lean -DwarningAsError=true HilbertKugaSatoToralEquidistribution.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `261e6d7126c2ab0b79052e6fb2a644c4cd671d06ba782f6ff1773db928c91af7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of Appendix A counterexample to Khayutin's principal-genus Lemma 6.13: for p > 3, p == 3 (mod 4), [Pic(O_E, Pi^{-1}) : Pic^{pg}] = (p-1)/2 exceeds 4^{omega(p)} = 4 for all p >= 11
Exact finite quotient check of local norm surjectivity (1 + kp)^2 == 1 + 2kp (mod p^2), quadratic Hecke reciprocity ker(chi_E) size (p-1)/2, CM determinant norm N_{E/F}, and P^r = SL_2 x| V^r associativity
Formalized p >= 11 counterexample lower bound, Hensel mod-p^2 square identity, CM matrix determinant identity, and discriminant conductor scaling across 20 Lean 4.36.0 theorems
