# Sweep #18745 — View-Adaptive Causal VAE Groups, Convex Geodesic View-Shift & View-Shift-RoPE Monotonicity (`arXiv:2612.09748`, Cycle #1628)

- **Date:** 2026-12-08
- **Paper:** *ViPFixer: View-Aware Video Diffusion with Anchored Photographic Memory for Repairing 3DGS*, `arXiv:2612.09748` (`3D Gaussian Splatting, Video Diffusion & Positional Encoding Geometry (cs.CV)`)
- **Contribution:** [#17478 — `contributions/2026-12-08_vipfixer_view_aware_diffusion/NOTE.md`](../contributions/2026-12-08_vipfixer_view_aware_diffusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18775` | **Lemma ID:** `LEM-2026-12-08-333316987`
- **Verification:** **CLEAN PASS** — python -W error verify_vipfixer_view_aware_diffusion.py -> CHECKS=74/74, OVERALL: ALL PASS; lean -DwarningAsError=true VipfixerViewAwareDiffusion.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `f68061b2b6c220c9f048ad68760775d03cabac85d8d42f366921b3721e7fb9f1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact algebraic proof of Wan causal VAE compression 4k + 1 -> k + 1 covering single-frame photo prefixes (k=0) and 53-frame benchmark rollouts (k=13 -> 14 latents)
Exact convex containment proof for squared geodesic view shift delta^2 = lam*theta^2 + (1-lam)*phi^2 and bounded monotone VSRoPE spacing tau_a = tau_{a-1} + 1 + J*tanh(|beta|*d_a/J)
Exact DL3DV abrupt view-shift repair audit across 52 sequences (153 view shifts): transition PSNR 18.03 -> 18.93 dB (+0.90), LPIPS 0.350 -> 0.253 (-27.7%), FID 52.76 -> 45.68
