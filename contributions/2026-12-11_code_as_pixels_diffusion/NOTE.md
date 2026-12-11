# Code as Pixels: Language Model Programs for Better Image Diffusion (`arXiv:2612.17346`)

- **Cycle:** `#3446` | **Contrib:** `#27201` | **Sweep:** `#30352`
- **Opportunity ID:** `OPP-2026-12-11-30257`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_code_as_pixels_diffusion.py`](./verify_code_as_pixels_diffusion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b704cd34d7ffaae73fcdade32181a4bcacc946d4ea3b4d3ae789be1a24099cad`
- **Lean 4.36.0 Module:** [`CodeAsPixelsDiffusion.lean`](./CodeAsPixelsDiffusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact preview-difference velocity recovery (x_k + (1 - sigma) v) - (x_k - sigma v) = v & convex reconstruction of x_k, unified target/source guidance velocity equivalence, and 0/1 mask drift-free compositing.

- Verified 3 exact-Q flow/diffusion-program suites confirming preview-difference velocity recovery, convex state reconstruction, and unified guidance equivalence
- Formalized 20 Init-only Lean 4.36.0 theorems including preview_diff_recovers_velocity, preview_convex_reconstructs_xk, and unified_velocity_equivalence (ALL_ZERO_BAD)
