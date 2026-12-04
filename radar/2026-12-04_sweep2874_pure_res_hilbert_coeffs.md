# Sweep #2874 — All-$i$ Divided-Difference & Discrete B-Spline Generalization of Hilbert Coefficients for Pure Resolutions (`arXiv:2612.05036`)

- **Date:** 2026-12-04
- **Paper:** Yukio Nakamura, Kaori Shimada & Kouki Yoshida, *Hilbert Coefficients of Cohen--Macaulay Graded Modules with Pure Resolutions*, `arXiv:2612.05036` (`math.AC`)
- **Contribution:** [#2799 — `contributions/2026-12-04_pure_res_hilbert_coeffs/NOTE.md`](../contributions/2026-12-04_pure_res_hilbert_coeffs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2897` | **Lemma ID:** `LEM-2026-12-04-333315630`
- **Verification:** Pure-stdlib zero-float exact-`Fraction` Python verifier `OVERALL: ALL PASS` (`1313 ms`, SHA-256 `acbb8dad5230d65623422351f2bc5237fe0f7b7201c7acbda15ad3104449f480`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3` axiom-free).

## Key Advances
1. **COMPLETE ALL-$i$ GENERALIZATION of Proposition 3.7, Lemma 4.3 & Theorem B (from $i \le 2$ to EVERY $i \ge 0$!):** Identifies $e_i(\pi(d)) = \prod_{j=1}^p(d_j-d_0)\cdot [d_0,\dots,d_p]\binom{\cdot}{p+i} = \prod_{j=1}^p(d_j-d_0)\sum_{a=d_0}^{d_p-p} w_d(a)\binom{a}{i}$ via strictly positive discrete B-spline weights $w_d(a) > 0$ ($\sum w_d = 1/p!$) and $\Delta^p\binom{a}{p+i} = \binom{a}{i}$.
2. **Exact All-$i$ Vanishing, Newton Monotonicity & Boij–Söderberg Bounds:** Proves $e_i(M) \ge 0$ and $e_i(M) = 0 \iff \overline{d}_p(M) \le p+i-1 \iff \mathrm{reg}(M) < i$ for ALL $i \ge 1$; proves $[\dots, d_k+1, \dots] - [\dots, d_k, \dots] = [\dots, d_k, d_k+1, \dots] \ge 0$ for ALL $i \ge 1$, yielding the full Boij–Söderberg bounds for $e_i(M)/\mu(M)$ for EVERY $i \ge 0$, plus sharpness witness $(0,2,3)\le(1,2,3)$ proving $\underline{d}_0=\overline{d}_0$ is necessary.
3. **Shifted $m$-Linear Formula Extending Theorem 3.10:** Closed-form convolution for $d=(d_0, d_0+m, \dots, d_0+m+p-1)$ certified across `875` tuples.
