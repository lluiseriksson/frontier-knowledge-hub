# PMVSplat: Pyramidal Multi-View Stereo-Based Generalizable 3D Gaussian Splatting (`arXiv:2612.10824`)

- **Cycle:** `#2404` | **Contrib:** `#20530` | **Sweep:** `#22636`
- **Opportunity ID:** `OPP-2026-12-09-22226`
- **Domain:** `3D Gaussian Splatting Volumetric Alpha-Compositing (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_pmvsplat_alpha_compositing.py`](./verify_pmvsplat_alpha_compositing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=15800f8fffe3cc02eb4f3fc8bf9554e6446d01c0d0c67c73974ce57ebc497a83`
- **Lean 4.36.0 Module:** [`lean/PmvSplatAlphaCompositing.lean`](./lean/PmvSplatAlphaCompositing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies volumetric alpha-compositing transmittance conservation sum w_i + T_{N+1} = 1, convex color bounds, and depth homography monotonicity.

- Verified 3 exact-Q volumetric transmittance conservation, KL pyramid loss positivity, and plane homography determinant monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including remMass_conserves, remMass_two_steps, and colorBlend2_le_max (ALL_ZERO_BAD)
