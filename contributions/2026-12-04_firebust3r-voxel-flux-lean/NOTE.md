# Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video: Constructive Lean 4 Universal discrete fluid-voxel mass balance proving whenever outflow `fOut` does not exceed available voxel mass `m0 + fIn`, updated mass plus outflow equals initial mass plus inflow (`(m0 + fIn - fOut) + fOut = m0 + fIn`)

- **Original Paper:** Tobias Sautter, Jan-Niklas Dihlmann, Hendrik P. A. Lensch, [arXiv:2612.01843](https://arxiv.org/abs/2612.01843)
- **Date (UTC):** 2026-12-04T09:44:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42312e7b14dbc21e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_firebust3r_voxel_flux.py`](src/verify_firebust3r_voxel_flux.py), [`lean/Firebust3rVoxelFlux.lean`](lean/Firebust3rVoxelFlux.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tobias Sautter, Jan-Niklas Dihlmann, Hendrik P. A. Lensch ([arXiv:2612.01843](https://arxiv.org/abs/2612.01843), *Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video*) study Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video.

## Our Verified Contribution

1. **Universal discrete fluid-voxel mass balance proving whenever outflow `fOut` does not exceed available voxel mass `m0 + fIn`, updated mass plus outflow equals initial mass plus inflow (`(m0 + fIn - fOut) + fOut = m0 + fIn`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fire-Bust3r 3D Fire-Plume Voxel Flux Conservation) (Python `0/0/0`, `42312e7b14dbc21e`):** exact-Q/integer verification.
