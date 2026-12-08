# Sweep #18219 — Nine-Parameter Gaussian Overlap Rule and Dale-Constrained Learning (`arXiv:2612.09229`, Cycle #1547)

- **Date:** 2026-12-08
- **Paper:** *A shape overlap rule that predicts fly wiring also lets networks learn*, `arXiv:2612.09229` (`Quantitative Biology & Neural Computation / Connectomics & Matrix-Free Learning (q-bio.NC, cs.NE)`)
- **Contribution:** [#17047 — `contributions/2026-12-08_neural_gaussian_overlap_dale/NOTE.md`](../contributions/2026-12-08_neural_gaussian_overlap_dale/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18249` | **Lemma ID:** `LEM-2026-12-08-333316906`
- **Verification:** **CLEAN PASS** — python -W error verify_neural_gaussian_overlap_dale.py -> CHECKS=32/32, OVERALL: ALL PASS; lean -DwarningAsError=true NeuralGaussianOverlapDale.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `6c71ce4f273f32b5ff753ee10c8459bbddb3047e1af0e4d8190b7db4d18e8871`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact 3D Gaussian convolution integral completion identity P1(x-mu1) + P2(x-mu2) = (P1+P2)(x-mu_*) + (S1+S2)^{-1}(mu1-mu2) and determinant identity over Q
Exact emergence of Dale's Principle from matrix-free factorization W_ij = a_j * O_ij with positive symmetric overlap O_ij = N(mu_i - mu_j; 0, Sigma_i + Sigma_j) > 0
Exact adjoint symmetry O^T = O equivalence between forward wiring error replay and sender coefficient gradient dL/da_j plus anisotropic orientation selectivity
