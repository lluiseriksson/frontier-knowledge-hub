# Variation of curves and rigidity of Wasserstein spaces (`arXiv:2612.09885`)

- **Cycle:** `#2793` | **Contrib:** `#22813` | **Sweep:** `#25249`
- **Opportunity ID:** `OPP-2026-12-09-25154`
- **Domain:** `Optimal Transport & Metric Geometry, Wasserstein Variation & Rigidity (math.MG, math.FA)`
- **Python Verifier (`-W error`):** [`verify_wasserstein_variation.py`](./verify_wasserstein_variation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c381cc163a404a1fe0b5e3b87241c181f701e6b96792b782f2e9c5023d90f30d`
- **Lean 4.36.0 Module:** [`lean/WassersteinVariationRigidity.lean`](./lean/WassersteinVariationRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies partition p-variation energy (d_W2^2=113/216), time-split action optimality (9/16), and comonotone S_3 optimal plan minimality (7/2).

- Verified 3 exact-Q suites covering geodesic p-variation partitions (d_W2^2=113/216), time-split action equality (9/16), and S_3 comonotone OT minimality (7/2)
- Formalized 20 Init-only Lean 4.36.0 theorems including comonotoneGap_factor, partLen3_telescopes, and convexBlend_upper (ALL_ZERO_BAD)
