# Sweep #11386 — Unordered General-Position Resolutions, Localized GL_n(F) Stability & Milnor K-Theory Cokernel (`arXiv:2512.18110`, Cycle #944)

- **Date:** 2026-12-06
- **Paper:** *Unordered resolutions and homological stability for linear groups*, `arXiv:2512.18110` (`Homological Stability, Linear Groups & Milnor K-Theory`)
- **Contribution:** [#10724 — `contributions/2026-12-06_vasilev_yagunov_unordered_resolutions_stability/NOTE.md`](../contributions/2026-12-06_vasilev_yagunov_unordered_resolutions_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11416` | **Lemma ID:** `LEM-2026-12-06-333316303`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_vasilev_yagunov_unordered_resolutions_stability.py`, `-W error`, 162 exact unordered S_k-coinvariant differential d^2=0, F_5^3 general-position determinant, and k!|(n-1)! localization checks, sha256 `466f8294233254209d8fb2dcd2ca1cc1b67b156ab3f3c662ca12addc40ce7d54`) + Lean 4.36.0 (`VasilevYagunovUnorderedResolutionsStability.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `466f8294233254209d8fb2dcd2ca1cc1b67b156ab3f3c662ca12addc40ce7d54`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Unordered General-Position Complex (Theorem): identifies relative rational GL_n(F) homology via S_k-coinvariant frames A~^{(n)}_* eliminating monomial subgroups.
- Localized Suslin-Nesterenko & Milnor K_n^M (Corollary 1, Corollary maincor2): establishes stability and sharp Milnor K-group cokernel with Z[1/(n-1)!] coefficients.
