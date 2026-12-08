# Sweep #18758 — Wakimoto/Drinfeld-Sokolov Irregular KZ-BPZ Duality, T-Duality Weights & QPII Zeros (`arXiv:2612.06809`, Cycle #1641)

- **Date:** 2026-12-08
- **Paper:** *Irregular Modules, Quantum Isomonodromy, and the Irregular KZ-BPZ Correspondence*, `arXiv:2612.06809` (`Representation Theory, Conformal Field Theory & Quantum Isomonodromy (math-ph, math.QA, math.RT)`)
- **Contribution:** [#17491 — `contributions/2026-12-08_irregular_kz_bpz_correspondence/NOTE.md`](../contributions/2026-12-08_irregular_kz_bpz_correspondence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18788` | **Lemma ID:** `LEM-2026-12-08-333317000`
- **Verification:** **CLEAN PASS** — python -W error verify_irregular_kz_bpz_correspondence.py -> CHECKS=49/49, OVERALL: ALL PASS; lean -DwarningAsError=true IrregularKzBpzCorrespondence.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `719774cff5efe3d43bed07502a39cc28a1fc5ffca0f1fe01221583fc168115f2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructive proof that Heisenberg contraction drops PBW filtration degree by exactly 2p and Riemann-Roch zero count m = d_inf + sum d_a - 2 yields 2 zeros for rank-3 Quantum Painleve II
Exact rational verification of Feigin-Frenkel central charge T-duality c(kappa) = c(1/kappa) = 13 - 6(kappa + kappa^-1) and degenerate Kac weight swap h_{1,2}(kappa) = h_{2,1}(1/kappa)
Exact verification of twisted Drinfeld-Sokolov Cartan shift chi_0 + kappa * d_nu and homogeneous screening period degrees N - |I| across spin components
