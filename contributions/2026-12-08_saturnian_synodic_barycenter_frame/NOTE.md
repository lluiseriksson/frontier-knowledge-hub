# Enhanced dynamical modeling of low-energy science orbits in the Saturnian multi-moon system (`arXiv:2612.11278`)

- **Cycle:** `#2201` | **Contrib:** `#18867` | **Sweep:** `#20653`
- **Opportunity ID:** `OPP-2026-12-08-20683`
- **Domain:** `CR3BP Astrodynamics & Saturnian Multi-Moon Orbits (nlin.CD, astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_saturnian_synodic_barycenter_frame.py`](./verify_saturnian_synodic_barycenter_frame.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a4014d6d7a7f7fc583b7e0c727c34b45c1167294132b1a40ec0d73117aadf33f`
- **Lean 4.36.0 Module:** [`lean/SaturnianSynodicBarycenterFrame.lean`](./lean/SaturnianSynodicBarycenterFrame.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact synodic barycenter equilibrium m_1 r_1 + m_2 r_2 = 0, separation r_1 - r_2 = D, and reduced-mass inertia identity.

- Verified 3 exact-Q Saturn-Titan and Saturn-Enceladus CR3BP primary frames confirming zero barycentric moment and exact separation
- Formalized 20 Init-only Lean 4.36.0 theorems including baryMoment_zero, sepScaled_exact, and inertiaScaled_exact (ALL_ZERO_BAD)
