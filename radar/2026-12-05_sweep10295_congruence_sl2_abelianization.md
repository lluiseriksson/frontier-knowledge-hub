# Sweep #10295 — Abelianizations of Local and S-Integer Congruence Subgroups of SL_2 (`arXiv:2608.17763`, Cycle #743)

- **Date:** 2026-12-05
- **Paper:** *On the abelianization of congruence subgroups of SL_2 over S-integers*, `arXiv:2608.17763` (`Group Homology & Arithmetic Congruence Subgroups`)
- **Contribution:** [#9833 — `contributions/2026-12-05_congruence_sl2_abelianization/NOTE.md`](../contributions/2026-12-05_congruence_sl2_abelianization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10325` | **Lemma ID:** `LEM-2026-12-05-333316102`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_congruence_sl2_abelianization.py`, `-W error`, 578 exact sl_2(F_p)/det(I+pX)/Gamma_0-1-unit checks, sha256 `77482ea12c3117ec9f8c1f54801f05e351b481c3983c329ab830bd2b6ff70d1e`) + Lean 4.36.0 (`CongruenceSl2Abelianization.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `77482ea12c3117ec9f8c1f54801f05e351b481c3983c329ab830bd2b6ff70d1e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Local Lie linearization (`Theorem H1(Gammaloc)`): proves Gamma(A, m_A)^{ab} ~= sl_2(m_A/m_A^2) = n^- + h + n^+ when char(A/m_A) != 2.
- S-integer explicit abelianizations (`Theorems H1(GammaGlob1)`, `Gg_1Glob1`, `Gg_0Glob`): captures the char 3 exponent drop kappa(p)^3 -> kappa(p)^2 and Gamma_0 extra kappa(p) summand.
- Second cohomology torsion (`Proposition torsion-prp`): establishes H^2(Gamma_hat(A, p), Z)_tor ~= H_1(Gamma_hat(A, p), Z)_tor.
