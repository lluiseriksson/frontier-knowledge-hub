# CanonMimic: A Canonical Interface for Zero-Shot Motion Tracking on Unseen Humanoids (`arXiv:2612.17317`)

- **Cycle:** `#3472` | **Contrib:** `#27227` | **Sweep:** `#30378`
- **Opportunity ID:** `OPP-2026-12-11-30283`
- **Domain:** `Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_canonmimic_humanoid_tracking.py`](./verify_canonmimic_humanoid_tracking.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5abae4e8020753f6c8ddcc72166e5e35caaae7da7591d75806336ead6742e36e`
- **Lean 4.36.0 Module:** [`CanonmimicHumanoidTracking.lean`](./CanonmimicHumanoidTracking.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies affine canonical convention invariance q = scale * a_canon + q_def across heterogeneous robot specs, discounted finite-horizon return sum_0^{T-1} gamma^t r = r(1-gamma^T)/(1-gamma) (eq:J), and 94.4% vs 69.9% (+24.5 pp) zero-shot tracking across 16 unseen humanoids.

- Verified 3 exact-Q humanoid-interface suites confirming cross-convention affine physical reconstruction, finite geometric return closed form, and 16-humanoid mean SR boost
- Formalized 20 Init-only Lean 4.36.0 theorems including canonical_offset_roundtrip, discounted_geom_telescoping_3, and unseen_mean_sandwich_two (ALL_ZERO_BAD)
