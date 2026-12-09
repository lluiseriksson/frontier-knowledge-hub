# Sweep #23665 — Positive Liouville Entropy near the Round Two-Sphere (`arXiv:2612.10547`, Cycle #2544)

- **Date:** 2026-12-09
- **Paper:** *Positive Liouville Entropy near the Round Two-Sphere*, `arXiv:2612.10547` (`Dynamical Systems, Differential Geometry & Geodesic Liouville Entropy (math.DS, math.DG)`)
- **Contribution:** [#21434 — `contributions/2026-12-09_sphere_liouville_metric/NOTE.md`](../contributions/2026-12-09_sphere_liouville_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23570` | **Verifier SHA-256:** `f8d9d65f0dc55123ee1a5051a0da20e028a767dbfa24aa0b7c3f506aac682a48`
- **Verification:** **CLEAN PASS** — `python -W error verify_sphere_liouville_metric.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SphereLiouvilleMetric.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q conformal symplectic duality, perturbed S^2 curvature positivity, and Liouville entropy lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including conformal_ham_invariant, fermi_det_nonneg, and entropy_gap_pos (ALL_ZERO_BAD)
