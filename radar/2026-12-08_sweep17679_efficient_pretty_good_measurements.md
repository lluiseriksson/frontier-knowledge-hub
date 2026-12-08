# Sweep #17679 — Efficient PGMs on Coherent Orbits, Fermionic Tomography & Keyl Measurement (`arXiv:2612.07952`, Cycle #1452)

- **Date:** 2026-12-08
- **Paper:** *Efficient pretty good measurements*, `arXiv:2612.07952` (`quant-ph`)
- **Contribution:** [#16532 — `contributions/2026-12-08_efficient_pretty_good_measurements/NOTE.md`](../contributions/2026-12-08_efficient_pretty_good_measurements/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-17709` | **Lemma ID:** `LEM-2026-12-08-333316811`
- **Verification:** **CLEAN PASS** — exact Weyl dimension, Casimir gap, OAA amplitude=1/2 & layer-complexity verifier (SHA-256 `035d699ebe342b82dbd64eb92ff7f497bac2aaf3b3750a6d5bb92c9da47985a5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Input-independent filter flag amplitude `p = 1/2` achieves unit certainty in one oblivious amplitude amplification step (`3p - 4p^3 = 1`).
- Quadratic Casimir second-highest-weight gap simplifies exactly to `C(lambda) - C(lambda - alpha) = 2*(lambda, alpha) > 0` across normalized simple roots.
- Poly-depth `eta`-approximations of sample-optimal PGMs for `n`-mode fermionic Gaussian states (`O(n^2 t^{-1}(t+n)^2[n+log(1/eta)])`) and Keyl measurement (`O(d(t+d^2)^2[d^2+t log d+log(1/eta)])`, despite `dim V_lam = 2^t` staircases).
