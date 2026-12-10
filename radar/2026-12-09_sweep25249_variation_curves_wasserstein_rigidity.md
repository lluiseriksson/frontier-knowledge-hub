# Sweep #25249 — Variation of curves and rigidity of Wasserstein spaces (`arXiv:2612.09885`, Cycle #2793)

- **Date:** 2026-12-09
- **Paper:** *Variation of curves and rigidity of Wasserstein spaces*, `arXiv:2612.09885` (`Optimal Transport & Metric Geometry, Wasserstein Variation & Rigidity (math.MG, math.FA)`)
- **Contribution:** [#22813 — `contributions/2026-12-09_variation_curves_wasserstein_rigidity/NOTE.md`](../contributions/2026-12-09_variation_curves_wasserstein_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25154` | **Verifier SHA-256:** `c381cc163a404a1fe0b5e3b87241c181f701e6b96792b782f2e9c5023d90f30d`
- **Verification:** **CLEAN PASS** — `python -W error verify_wasserstein_variation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WassersteinVariationRigidity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering geodesic p-variation partitions (d_W2^2=113/216), time-split action equality (9/16), and S_3 comonotone OT minimality (7/2)
- Formalized 20 Init-only Lean 4.36.0 theorems including comonotoneGap_factor, partLen3_telescopes, and convexBlend_upper (ALL_ZERO_BAD)
