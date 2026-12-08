# Two-sided bounds on the energy norm error of frozen neural networks for layered diffusion (`arXiv:2612.11170`)

- **Cycle:** `#1898` | **Contrib:** `#18409` | **Sweep:** `#19905`
- **Opportunity ID:** `OPP-2026-12-08-19935`
- **Domain:** `Numerical Analysis & Scientific ML Certificates (math.NA)`
- **Python Verifier (`-W error`):** [`verify_layered_diffusion_energy_bounds.py`](./verify_layered_diffusion_energy_bounds.py) — `CHECKS=35`, `OVERALL: ALL PASS`, `CERT_SHA256=bef58bdf256a332a26d9a815d346333a847dc647b0337d2bc25f0cb80f042762`
- **Lean 4.36.0 Module:** [`lean/LayeredDiffusionEnergyBounds.lean`](./lean/LayeredDiffusionEnergyBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives rigorous computable two-sided energy norm error enclosures D = max(0, sqrt(l) - delta_n) <= E <= U = sqrt(h) + delta_n via 6x6 certified panel quadrature and rational residual continuation.

- Verified exact Q two-sided endpoint enclosures, 6x6 symmetric tensor quadrature normalization, truncation interval widths 2*r_K, and continuous flux balance across layered conductivity jumps
- Formalized 20 Init-only Lean 4.36.0 theorems for max(0, sqrt(l)-delta) <= E <= sqrt(h)+delta, width formula (sh-sl)+2*d, and 36-node tensor accounting (ALL_ZERO_BAD)
