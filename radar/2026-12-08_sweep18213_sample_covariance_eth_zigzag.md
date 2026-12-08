# Sweep #18213 — Sample Covariance ETH with Optimal Hilbert-Schmidt Scaling (`arXiv:2612.09201`, Cycle #1541)

- **Date:** 2026-12-08
- **Paper:** *Eigenstate Thermalization Hypothesis for Sample Covariance Matrices with General Covariance*, `arXiv:2612.09201` (`Probability Theory / Random Matrices & Mathematical Physics (math.PR)`)
- **Contribution:** [#17041 — `contributions/2026-12-08_sample_covariance_eth_zigzag/NOTE.md`](../contributions/2026-12-08_sample_covariance_eth_zigzag/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18243` | **Lemma ID:** `LEM-2026-12-08-333316900`
- **Verification:** **CLEAN PASS** — python -W error verify_sample_covariance_eth_zigzag.py -> CHECKS=81/81, OVERALL: ALL PASS; lean -DwarningAsError=true SampleCovarianceEthZigzag.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `2352c3a06721172da3dfe1cec290e2ec11cb4a0656e3bd5f82755d6f22974b4a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Pythagorean SVD Q-linearization H = [[0, Y], [Y^*, 0]] verifying paired eigenvalues +/- sigma_i, |P - N| null vectors, and singular-vector overlaps
Exact rank-r Hilbert-Schmidt improvement <|A|^2>/N = r/N^2 <= 1/N improving N^{-1/2} operator-norm bounds to N^{-1} at bounded rank
Exact uniform ellipticity c_cov <= Sigma_t <= C_cov preservation along zig-flow Sigma_t = w*Sigma_0 + (1-w)*I_P and two-regular vs general local-law exponent gaps
