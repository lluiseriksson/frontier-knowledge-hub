# Conformal Soliton Resolution: Formulation, Lorentz Rigidity, and Threshold Equivalences (`arXiv:2612.11685`)

- **Cycle:** `#1749` | **Contrib:** `#17920` | **Sweep:** `#19311`
- **Opportunity ID:** `OPP-2026-12-08-19341`
- **Domain:** `Hyperbolic PDEs & Dispersive Dynamics (math.AP)`
- **Python Verifier (`-W error`):** [`verify_conformal_soliton_resolution_equivalences.py`](./verify_conformal_soliton_resolution_equivalences.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=bc35036dcc4d4559d4bf6323b2fb87fe83a9263f5af254921e7023f3d50ddec4`
- **Lean 4.36.0 Module:** [`lean/ConformalSolitonResolutionEquivalences.lean`](./lean/ConformalSolitonResolutionEquivalences.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes equivalences for conformal soliton resolution in 3D focusing energy-critical wave equations, Lorentz-boost rigidity for |beta|<1, and threshold B_0 > 2 m_g.

- Verified exact rational Lorentz invariance E'^2 - |P'|^2 = E^2 - |P|^2 under subluminal boosts |beta| < 1 and Minkowski reverse triangle inequality (E1+E2)^2 - |P1+P2|^2 >= (m1+m2)^2
- Checked threshold ordering across ground-state mass m_g, Weth sign-changing mass gap 2*m_g + delta, and fixed-profile threshold B_0 > 2*m_g
- Formalized 20 Init-only Lean 4.36.0 theorems including polynomial boost_one_d_identity (c*e - b*p)^2 - (c*p - b*e)^2 = (c^2 - b^2)*(e^2 - p^2), Weth gap inequalities, and rest-mass homogeneity (ALL_ZERO_BAD)
