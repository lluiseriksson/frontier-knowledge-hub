# Sweep #10306 — Grothendieck-Witt Invariance Under Subintegral Extensions & Quadratic Cancellation (`arXiv:2608.08012`, Cycle #754)

- **Date:** 2026-12-05
- **Paper:** *Invariance of Grothendieck-Witt groups under subintegral extensions and cancellation of quadratic spaces*, `arXiv:2608.08012` (`Hermitian K-Theory, Quadratic Spaces & Subintegral Extensions`)
- **Contribution:** [#9844 — `contributions/2026-12-05_gw_subintegral_cancellation/NOTE.md`](../contributions/2026-12-05_gw_subintegral_cancellation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10336` | **Lemma ID:** `LEM-2026-12-05-333316113`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gw_subintegral_cancellation.py`, `-W error`, 225 exact cusp-Swan-subintegral/GW_0^[0,2]/Witt-index checks, sha256 `4f6dead6c0b66b45146747a10dc40f838d9c8ebbdc70d4833a4de05534b89018`) + Lean 4.36.0 (`GwSubintegralCancellation.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `4f6dead6c0b66b45146747a10dc40f838d9c8ebbdc70d4833a4de05534b89018`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Hermitian Ischebeck invariance (`Theorem 1`): proves GW_0^{[0]} (symmetric) and GW_0^{[2]} (symplectic) are invariant under finite subintegral extensions with 1/2 in R, showing failure at odd shifts.
- Geometric-subring cancellation (`Theorem 2`): extends Roy/Parimala cancellation to quadratic spaces of Witt index >= d+1 over geometric subrings of R[T].
- Seminormality bridge: connects Traverso-Swan's b^3 = c^2 conductor characterization directly to Hermitian K_0.
