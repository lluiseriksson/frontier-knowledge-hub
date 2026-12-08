# Sweep #19905 — Two-sided bounds on the energy norm error of frozen neural networks for layered diffusion (`arXiv:2612.11170`, Cycle #1898)

- **Date:** 2026-12-08
- **Paper:** *Two-sided bounds on the energy norm error of frozen neural networks for layered diffusion*, `arXiv:2612.11170` (`Numerical Analysis & Scientific ML Certificates (math.NA)`)
- **Contribution:** [#18409 — `contributions/2026-12-08_layered_diffusion_energy_bounds/NOTE.md`](../contributions/2026-12-08_layered_diffusion_energy_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19935` | **Verifier SHA-256:** `bef58bdf256a332a26d9a815d346333a847dc647b0337d2bc25f0cb80f042762`
- **Verification:** **CLEAN PASS** — `python -W error verify_layered_diffusion_energy_bounds.py` -> `CHECKS=35`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LayeredDiffusionEnergyBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q two-sided endpoint enclosures, 6x6 symmetric tensor quadrature normalization, truncation interval widths 2*r_K, and continuous flux balance across layered conductivity jumps
- Formalized 20 Init-only Lean 4.36.0 theorems for max(0, sqrt(l)-delta) <= E <= sqrt(h)+delta, width formula (sh-sl)+2*d, and 36-node tensor accounting (ALL_ZERO_BAD)
