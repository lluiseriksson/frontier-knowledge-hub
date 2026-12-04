# arXiv:2612.06010 — Odd PT-Symmetric Oscillators via Cross-Ratios

- **Paper:** *Odd $\PT$-symmetric oscillators: counting and reality of the spectrum through cross-ratios* (`arXiv:2612.06010`, `math-ph`, Thierry Ramond)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #355
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float $\mathbb{Q}(i)$ cross-ratio, Blaschke, fifth-power threshold & Weyl verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Projective Configuration, Cross-Ratios & Blaschke Factor Identity (`Sec 3–4`):**
   - Verified exact Möbius homography invariance of $[a,b,c,d]$ over $\mathbb{Q}(i)$, the Blaschke gap identity $|\lambda - \bar w|^2 - |\lambda - w|^2 = 4\,\Im\lambda\,\Im w$ (`48` tests), dihedral sector symmetries on $\mathbb{Z}/(2n+3)\mathbb{Z}$, initial phase $\arg\mathfrak{b}_n(0) = \frac{\pi}{2} + \frac{\theta_*}{2}$, and `p:identite` chord congruences (`196` checks across $n = 1..14$).

2. **Theorem 1.5 (`th:nonhom`) — Nonhomogeneous Potential $i(x^3 + \alpha x)$ Beyond $\alpha \ge 0$:**
   - Verified Riccati cancellation $Q + \gamma(w' - w^2) = r(\frac{7}{2}\gamma k r^{-1/2} + 3y\gamma r + (\alpha - 3y^2)\cos\vartheta)$ across `144` rational parameter tuples, trigonometric parabola $\frac{\gamma^2\cos 3\vartheta}{\cos^3\vartheta} = 4\sin^2\vartheta(1 - 4\sin^2\vartheta) \le \frac{1}{4}$ with $\sin^2\vartheta = \frac{1}{8}$, critical point $y_*^5 = \frac{49}{4608}$, and exact fifth-power integer enclosures proving:
     $$-2.4365 < -5 \times 3^{1/5} \times 7^{4/5} \times 2^{-18/5} < -2.4364,$$
     plus the $y=0$ baseline enclosure $\in (-1.9559, -1.9558)$ (factor $3^{1/5}$ improvement, rounding to $-1.956$) and complex imaginary-translation identity $x = t + i\beta/3$ (`27` tests).

3. **Weyl Counting Function Remainder (`Theorem 1.2`):**
   - Verified exact quantization remainder $|R(\lambda)| \le \frac{1}{2}$ at jump intervals `j = 0..7` (`80` checks).

## Artifacts
- Zero-float Python verifier: [`verify_pt_oscillators.py`](verify_pt_oscillators.py)
- Deterministic JSON certificate: [`cert_pt_oscillators.json`](cert_pt_oscillators.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`PtOscillators.lean`](PtOscillators.lean)
