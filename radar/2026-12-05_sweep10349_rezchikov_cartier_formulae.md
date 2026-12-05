# Sweep #10349 — Noncommutative Cartier Formulae: Cap-Cyclotomic Compatibility and Quantum p-Curvature (`arXiv:2607.05360`, Cycle #797)

- **Date:** 2026-12-05
- **Paper:** *Noncommutative Cartier Formulae*, `arXiv:2607.05360` (`Cyclotomic Spectra, THH & Symplectic Quantum Steenrod Operations`)
- **Contribution:** [#9887 — `contributions/2026-12-05_rezchikov_cartier_formulae/NOTE.md`](../contributions/2026-12-05_rezchikov_cartier_formulae/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10379` | **Lemma ID:** `LEM-2026-12-05-333316156`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_rezchikov_cartier_formulae.py`, `-W error`, 246 exact cap-norm/mod-p-Cartier-curvature checks, sha256 `b3c10b43602808de0afa490174cedc5fa4f20a4eaec502907c49dda1cd97d19a`) + Lean 4.36.0 (`RezchikovCartierFormulae.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b3c10b43602808de0afa490174cedc5fa4f20a4eaec502907c49dda1cd97d19a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cyclotomic cap compatibility: establishes the homotopy-commutative square relating THC cap THH to Phi^{C_p}(N_e^{C_p} THC smash THH) -> Phi^{C_p} THH.
- Relative Cartier formula over F_p: conjugates interior product on differential forms by the Cartier isomorphism and expresses GGM p-curvature as equivariant cap product.
- Quantum Steenrod mirror symmetry: proves rational CY symplectic quantum connection p-curvature computes Z/pZ-equivariant genus-0 Gromov-Witten invariants.
