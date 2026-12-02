# Sweep #367 — Almost Optimal Self-Correcting Quantum Memories in D >= 3: Direct Odd-Subspace Canonical-Path Poincaré Sharpening (96*exp(+beta*Delta) Exponential Gain, Exact Arrhenius Exponent) (`arXiv:2612.02133`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Andrew C. Yuan (Iceberg Quantum) ([arXiv:2612.02133](https://arxiv.org/abs/2612.02133))
- **Contribution:** `contributions/2026-12-02_self-correcting-d-ge-3-memories-direct-odd-poincare-96-exp-delta-sharpening` (#349)
- **Verification:** Python `0/0/0` (`ff4f063d96916e49`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Direct Odd-Subspace Canonical-Path Poincaré Bound (`96 * (n/tau) * exp(+beta * Delta)` Exponential Gain over Cheeger):** applying Cauchy-Schwarz directly to `2*g(e) = g(e) - g(e+l) = sum_{t=0}^{tau-1}(g(e+l_t) - g(e+l_{t+1}))` along the monotone Bravyi-Terhal path proves `lambda_odd^HB >= (1/tau) * exp(-beta * Delta) >= (1/n) * exp(-beta * Delta)` (bypassing Cheeger squaring!), halving `2*beta*Delta -> 1*beta*Delta` to the exact Arrhenius exponent and attaining exact constant-1 equality at `tau = 1, Delta = 0`!
  - **Exact Finite-Code Rational Rayleigh Certification (`9600x` Gain on 3-Qubit Cyclic Code):** verified across 48 exact rational Rayleigh-quotient checks on 1-, 2-, and 3-qubit codes.
  - **Exact `2x` Conductance Sharpening & Exact Thermal-Encoding Norm `2^{(n+k)/2}`:** tightens `Phi(S) >= (1/2) e^{-beta Delta}` (vs `1/4`) and exact `|ker S| = 2^{n+k}` halving `log ||h_0||_2` when `k << n`.
