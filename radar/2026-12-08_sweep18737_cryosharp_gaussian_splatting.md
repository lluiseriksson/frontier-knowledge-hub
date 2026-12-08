# Sweep #18737 — Mass-Preserving Gaussian Splitting, Half-Subset Residual Evidence & Deferred Strike Relocation (`arXiv:2612.09739`, Cycle #1620)

- **Date:** 2026-12-08
- **Paper:** *CryoSHARP: A Unified Gaussian Splatting Framework for Homogeneous and Heterogeneous Cryo-EM Reconstruction*, `arXiv:2612.09739` (`Structural Biology, 3D Gaussian Splatting & Cryo-EM Reconstruction (physics.bio-ph, cs.CV)`)
- **Contribution:** [#17470 — `contributions/2026-12-08_cryosharp_gaussian_splatting/NOTE.md`](../contributions/2026-12-08_cryosharp_gaussian_splatting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18767` | **Lemma ID:** `LEM-2026-12-08-333316979`
- **Verification:** **CLEAN PASS** — python -W error verify_cryosharp_gaussian_splatting.py -> CHECKS=29/29, OVERALL: ALL PASS; lean -DwarningAsError=true CryosharpGaussianSplatting.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `9e7f81c86f0f5efac24c0800ef6e328b6644a910126e2791746105f47cbcf499`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational verification of density-preserving 3D Gaussian child splitting (amplitude halved, scale reduced by 8/5) and homogeneous/heterogeneous growth budgets (60k->120k vs 4,096->8,192 x 128 states)
Exact half-subset residual-gradient score verification showing aligned gradients scale linearly as 2M while opposing spurious noise gradients cancel identically to zero
Constructive automaton proof of two-strike deferred solvent relocation (|C_max(U_k)| >= 0.9*|U_k|, max(p_A,p_B) < 0.05) plus CryoBench IgG-RL/Tomotwin-100 (+0.045/+0.060 AUC) & >5x speedup checks
