# Sweep #10302 — Equivariant Bokstedt Periodicity & ETHH of Complex Cobordism MU_G (`arXiv:2608.11376`, Cycle #750)

- **Date:** 2026-12-05
- **Paper:** *Computations in equivariant topological Hochschild homology*, `arXiv:2608.11376` (`Equivariant Stable Homotopy, ETHH & Trace Methods`)
- **Contribution:** [#9840 — `contributions/2026-12-05_ethh_bokstedt_complex_cobordism/NOTE.md`](../contributions/2026-12-05_ethh_bokstedt_complex_cobordism/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10332` | **Lemma ID:** `LEM-2026-12-05-333316109`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ethh_bokstedt_complex_cobordism.py`, `-W error`, 809 exact Gamma[a]-divided-power/Tate-pullback-series/SU-Betti checks, sha256 `2c8b4448f4316772dd7b70ee4acc3e72df9afb89f2e9d04904147ecedd450f47`) + Lean 4.36.0 (`EthhBokstedtComplexCobordism.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `2c8b4448f4316772dd7b70ee4acc3e72df9afb89f2e9d04904147ecedd450f47`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Equivariant Bokstedt periodicity (`Theorems thm:introBokstedt`, `introthm: geo of ETHH hfp`): computes both geometric fixed points Gamma[a] x F_p[b,c] x Lambda[d,e] and C_p-fixed points via Tate square.
- Multiplicative Thom factorization (`Theorems FH-Thom-multiplicative`, `introthm:identification-of-ETHH-of-MU_G`): proves G-E_infty equivalence Res ETHH(MU_G) ~= MU_G ^ Sigma^infty_+ SU_G.
- Abelian & Real cobordism groups (`Theorem introthm: homotopy of ETHH(MU_G)`, `introthm-ETHH-MUR`): determines pi_*^H(ETHH(MU_G)) and RO(C_2)-graded ETHH(MU_R).
