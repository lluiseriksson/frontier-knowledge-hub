# Density-Gradient Mean-Field Games (`arXiv:2612.08763`)

- **Cycle:** `#3211` | **Contrib:** `#25466` | **Sweep:** `#28337`
- **Opportunity ID:** `OPP-2026-12-10-28242`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_density_gradient_mfg.py`](./verify_density_gradient_mfg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ca66cb666ca2ed6691c2322b792482c73d74d029949cbd5ab6407bf0807b46ca`
- **Lean 4.36.0 Module:** [`DensityGradientMfg.lean`](./DensityGradientMfg.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies directional gradient regularization saturation p_+ - p_+^3/(sigma^2 + p_+^2) = p_+ sigma^2/(sigma^2 + p_+^2) >= 0 eq:directional, Sobolev exponent eta = 1 - 3/r eq:embedding, and Ehrling interpolation bound eq:ehrling.

- Verified 3 exact-Q MFG PDE suites confirming bounded directional regularization, positive parabolic Holder exponent eta in (0, 1), and Ehrling estimate 9 <= 12
- Formalized 20 Init-only Lean 4.36.0 theorems including directional_phi_cleared_gap, sobolev_eta_positive, and directional_cost_monotone (ALL_ZERO_BAD)
