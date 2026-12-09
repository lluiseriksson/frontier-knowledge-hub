# Sweep #22636 — PMVSplat: Pyramidal Multi-View Stereo-Based Generalizable 3D Gaussian Splatting (`arXiv:2612.10824`, Cycle #2404)

- **Date:** 2026-12-09
- **Paper:** *PMVSplat: Pyramidal Multi-View Stereo-Based Generalizable 3D Gaussian Splatting*, `arXiv:2612.10824` (`3D Gaussian Splatting Volumetric Alpha-Compositing (cs.CV)`)
- **Contribution:** [#20530 — `contributions/2026-12-09_pmvsplat_alpha_compositing/NOTE.md`](../contributions/2026-12-09_pmvsplat_alpha_compositing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22226` | **Verifier SHA-256:** `15800f8fffe3cc02eb4f3fc8bf9554e6446d01c0d0c67c73974ce57ebc497a83`
- **Verification:** **CLEAN PASS** — `python -W error verify_pmvsplat_alpha_compositing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PmvSplatAlphaCompositing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q volumetric transmittance conservation, KL pyramid loss positivity, and plane homography determinant monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including remMass_conserves, remMass_two_steps, and colorBlend2_le_max (ALL_ZERO_BAD)
