# Fermi-Sea Topology Changes and Lifshitz Transitions at High-Symmetry Points and Lines in Two Dimensions (`arXiv:2612.09012`)

- **Cycle:** `#3113` | **Contrib:** `#25003` | **Sweep:** `#27794`
- **Opportunity ID:** `OPP-2026-12-10-27699`
- **Domain:** `Mesoscale Physics / High Energy Theory / Math Physics (cond-mat.mes-hall; hep-th; math-ph)`
- **Python Verifier (`-W error`):** [`verify_lifshitz_wallpaper_fermi.py`](./verify_lifshitz_wallpaper_fermi.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=762725394272c245cb7d49a68cc4f6c7f93976cfa6b243cbe4e55579493b7891`
- **Lean 4.36.0 Module:** [`LifshitzWallpaperFermi.lean`](./LifshitzWallpaperFermi.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies C3 Lifshitz saddle energy 4*alpha^3/(27*b^2) and cubic factorization eq:c3split, p3 band-curvature sum rule alpha_Gamma + alpha_K + alpha_K' = 0 eq:p3model, and Cn selection rule lem:monomials.

- Verified 3 exact-Q Fermi-surface Lifshitz suites confirming double-root saddle factorization, exact p3 curvature sum cancellation across high-symmetry points, and mod-n selection rules
- Formalized 20 Init-only Lean 4.36.0 theorems including c3_saddle_energy_cleared, c3_saddle_residual_factored, and p3_curvature_sum_rule (ALL_ZERO_BAD)
