# Two-sided bounds on the energy norm error of frozen neural networks for layered diffusion (`arXiv:2612.11170`)

- **Author:** Sixian Zeng (`math.NA`)
- **Sweep:** `#1898` (`OPP-2026-12-08-19935`) | **Cycle:** `#1898` | **Contrib:** `#18409`
- **Verification:**
  - Exact-Q Python (`python -W error verify_layered_diffusion_energy_bounds.py`)
  - Constructive Lean 4.36.0 `Init`-only (`lean/LayeredDiffusionEnergyBounds.lean`, `20` theorems, `ALL_ZERO_BAD`)
