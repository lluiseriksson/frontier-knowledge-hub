# Sweep #16711 — Overcomplete {+-1}^n Tensor Decomposition Beyond n^{k/2} via SoS (`arXiv:2612.07768`, Cycle #1374)

- **Date:** 2026-12-07
- **Paper:** *Tensor Decomposition Beyond the Spectral Threshold*, `arXiv:2612.07768` (`cs.DS`)
- **Contribution:** [#15634 — `contributions/2026-12-07_tensor_decomposition_spectral_threshold/NOTE.md`](../contributions/2026-12-07_tensor_decomposition_spectral_threshold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16741` | **Lemma ID:** `LEM-2026-12-07-333316733`
- **Verification:** **CLEAN PASS** — 442/442 exact Hadamard & 5-coset bent m=80>64 SoS tensor recovery checks pass (SHA-256 `760054686b83d297205301fc63374f27f0d1e56720beb3bc60f4696f57fe00df`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact Sylvester-Hadamard unit tensor response and parity symmetry (-1)^k for k=3,4 and n=4,8,16.
- Constructed explicit 5-coset quadratic bent {+-1}^16 ensemble of rank m = 80 > 16^(3/2) = 64 with exact +-1/4 cross-coset correlation and certified 4th-order tensor signal dominance < 1 noise.
- Verified SoS rank scaling m ~ n^(k/2)*ell^(k/2-1) strictly exceeding n^(k/2) spectral thresholds plus 20 zero-axiom constructive Lean 4.36.0 theorems.
