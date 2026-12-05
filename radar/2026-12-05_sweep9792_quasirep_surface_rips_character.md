# Sweep #9792 — Classification of Group Quasi-Representations via Equivariant K-Theory Characters (`arXiv:2610.17196`, Cycle #685)

- **Date:** 2026-12-05
- **Paper:** *Classifying quasi-representations of groups via their characters*, `arXiv:2610.17196` (`Operator Algebras & Equivariant K-Theory / Geometric Group Theory`)
- **Contribution:** [#9408 — `contributions/2026-12-05_quasirep_surface_rips_character/NOTE.md`](../contributions/2026-12-05_quasirep_surface_rips_character/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9822` | **Lemma ID:** `LEM-2026-12-05-333316044`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_quasirep_surface_rips_character.py`, `-W error`, 56 exact surface K-theory/winding/Chern checks, sha256 `fe673d1782a5759d9fa5059fe1bb0c94b92a76b440c2a6c96d686565d529f131`) + Lean 4.36.0 (`QuasirepSurfaceRipsCharacter.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `fe673d1782a5759d9fa5059fe1bb0c94b92a76b440c2a6c96d686565d529f131`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Qualitative and quantitative character isomorphism (`Cor cor:amenable-character`, `Thm thm:main-quantitative`, `Thm thm:main-QD-LP`): establishes `chi: QR(G) -> varprojlim K_G^0(P_d(G))` as an isomorphism with finite `(F, eps) <-> d` Rips-scale control for amenable groups and Haagerup groups whose `C^*_max(G)` is quasidiagonal with LP.
Explicit surface group classification (`Thm thm:main-surface`, `Cor cor:surface-character-classification`): proves `QR(Gamma_g) ~= K^0(Sigma_g) ~= Z^2` (`g >= 2`), uniquely determined by virtual rank `dim q` and winding number `(1/(2 pi i)) Tr log Prod_{j=1}^g [q(a_j), q(b_j)]`.
Delocalized Chern obstruction (`Intro`): nonzero positive-degree Chern character `c_1` prevents stable equivalence with genuine finite-dimensional unitary representations (`56` exact checks in `verify_quasirep_surface_rips_character.py`).
