# Sweep #18158 — Roberts-Sengul Critical Dynamical Exponent (8/3)^(1/3) & Uniform Rank-One Envelope (`arXiv:2612.07606`, Cycle #1486)

- **Date:** 2026-12-08
- **Paper:** *The Sharp Dynamical Maximum of the Critical Erdos-Renyi Random Graph*, `arXiv:2612.07606` (`math.PR`)
- **Contribution:** [#16986 — `contributions/2026-12-08_dynamical_er_sharp_max/NOTE.md`](../contributions/2026-12-08_dynamical_er_sharp_max/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18188` | **Lemma ID:** `LEM-2026-12-08-333316845`
- **Verification:** **CLEAN PASS** — exact Q critical balance beta*^3=8/3, Aldous rank-one Cauchy-Schwarz & union window verifier (SHA-256 `6c0dd978e0f35d0a619d8ce1200d1a2c870a92a7eb4f38c64b8f9db23688339d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Unit-interval dynamical ER resampling yields O(n^{1/3}) attempts against static tail exp(-beta^3 log n / 8), uniquely pinning (beta*)^3 = 8/3 above (8/9).
- Rank-one core decomposition graphs W(x, q) satisfy uniform Aldous envelope inequalities sigma_2^2 <= sigma_1 sigma_3 and sigma_3 / sigma_2^3 <= x_max / sigma_2^2.
- Resampling subinterval union graphs keep edge probabilities within the critical window (n*p_u - 1)*n^{1/3} = O(1).
