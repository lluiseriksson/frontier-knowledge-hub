# Sweep #5166 — Odd PT-Symmetric Oscillators via Cross-Ratios & Spectral Reality (`arXiv:2612.06010`, Cycle #355)

- **Date:** 2026-12-04
- **Paper:** *Odd PT-symmetric oscillators: counting and reality of the spectrum through cross-ratios*, `arXiv:2612.06010` (`math-ph`)
- **Contribution:** [#5020 — `contributions/2026-12-04_pt_symmetric_oscillators/NOTE.md`](../contributions/2026-12-04_pt_symmetric_oscillators/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5191` | **Lemma ID:** `LEM-2026-12-04-333315715`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Q(i) cross-ratio Mobius invariance, Blaschke gap identity, dihedral sector congruences, Riccati cancellation, fifth-power alpha > -2.4364 proof, and Weyl jump remainders (SHA-256 `ad5caf038ff5084432e6fb26f9213af4c78998ef0b04ba2cb08e6879f41f0c53`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Cross-Ratios, Blaschke Factors & Dihedral Sectors (`Sec 3–4`)**: Exact $\mathbb{Q}(i)$ M\u00f6bius invariance of $[a,b,c,d]$, 72 Blaschke modulus identities $|\lambda - \bar w|^2 - |\lambda - w|^2 = 4\,\Im\lambda\,\Im w$, initial phase $\arg\mathfrak{b}_n(0) = \pi/2 + \theta_*/2$, and 210 chord congruences across $n=1..14$.
- **Nonhomogeneous Cubic Spectral Threshold (`Theorem 1.5`, `Sec 6`)**: Verified exact Riccati cubic cancellation across 144 tuples, trigonometric parabola $\le 1/4$ at $\sin^2\vartheta=1/8$, critical point $y_*^5=49/4608$, and integer fifth-power enclosures proving $-2.4365 < -5\cdot 3^{1/5}\cdot 7^{4/5}\cdot 2^{-18/5} < -2.4364$ (improving $y=0$ threshold $\in(-1.9559,-1.9558)$ by $3^{1/5}$), plus 27 complex imaginary-translation checks.
- **Weyl Counting Function Remainder (`Theorem 1.2`)**: Verified exact step remainder $|R(\lambda)| \le 1/2$ across 80 grid points in $j=0..7$.
