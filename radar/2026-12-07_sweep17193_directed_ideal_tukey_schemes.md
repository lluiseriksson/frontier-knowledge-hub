# Sweep #17193 — Directed Ideal Tukey Schemes (`arXiv:2612.07515`, Cycle #1411)

- **Date:** 2026-12-07
- **Paper:** *Directed schemes of ideals and cardinal characteristics, II: the null additive ideal*, `arXiv:2612.07515` (`math.LO`)
- **Contribution:** [#16081 — `contributions/2026-12-07_directed_ideal_tukey_schemes/NOTE.md`](../contributions/2026-12-07_directed_ideal_tukey_schemes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17223` | **Lemma ID:** `LEM-2026-12-07-333316770`
- **Verification:** **CLEAN PASS** — verify_directed_ideal_tukey_schemes.py verified antitonic directed scheme intersection I^*, C_{I_0} <=_T C_{I_1}, and Cantor group additive ideal closure (SHA-256 `d56e2e633cb5fe685b2f1ca47e524584a0b5e65346fc44ff8cddd09f88372467`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized `RelSys`, Tukey morphisms (`TukeyHom`), composition (`tukeyComp`), and binary product monotonicity (`tukeyProd`) cleanly in zero-axiom Lean 4.36.0.
- Proved directed-scheme antitonicity, cofinal intersection containment, and Cantor group XOR cancellation (`cantor_involution`, `cantor_trans_cancel`).
- Proved `additiveIdeal_subset_zero` and verified discrete Tukey witnesses over `I^* = cap I_s` and `(Z/2Z)^3` additive ideals.
