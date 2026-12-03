# Sweep #575 — Primes in Arithmetic Progressions Between Consecutive Cubes: Constructive Lean 4 Cube-Gap Mod-6 Congruence, Trapezoidal Smoothing Kernel Symmetry & Reduced Residue Necessity (`arXiv:2612.01218`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Adrian Dudek & Ethan Simpson Lee ([arXiv:2612.01218](https://arxiv.org/abs/2612.01218))
- **Contribution:** `contributions/2026-12-03_primes-ap-short-intervals-cubes-and-trapezoidal-kernel-lean` (#559)
- **Verification:** Python `0/0/0` (`dbf06cab64038d70`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Consecutive-Cube Gap Mod-6 & Trapezoidal Kernel Symmetry (Lean 4 `3/3`, `0 Classical.choice`):** proves `(n+1)^3 - n^3 = 3n^2+3n+1 ≡ 1 (mod 6)`, exact trapezoidal reflection symmetry `w(a+b-x) = w(x)`, and `gcd(a,q)=1` necessity.
  - **316-Check Short-Interval AP & Trapezoidal Audit (`0/0/0`):** verifies 200 cube gaps, 26 mod-4/6 prime intervals, and 90 trapezoidal kernels.
