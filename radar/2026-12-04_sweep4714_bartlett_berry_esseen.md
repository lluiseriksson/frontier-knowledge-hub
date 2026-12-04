# Sweep #4714 — Sharp Berry--Esseen Bounds under Bartlett Studentization (`arXiv:2612.05957`, Cycle #340)

- **Date:** 2026-12-04
- **Paper:** *Sharp Berry--Esseen bounds for weakly dependent sums under Bartlett studentization*, `arXiv:2612.05957` (`math.PR` / `math.ST`)
- **Contribution:** [#4612 — `contributions/2026-12-04_bartlett_berry_esseen/NOTE.md`](../contributions/2026-12-04_bartlett_berry_esseen/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4739` | **Lemma ID:** `LEM-2026-12-04-333315700`
- **Verification:** **CLEAN PASS** — pure-stdlib $\mathbb{Q}$ Fejér/linearization/spectral verifier `OVERALL: ALL PASS` (SHA-256 `76277789161549bad1ac304f6eddc4ce45c893b19d1d471c8f4a897ce42e2253`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Bartlett Quadratic Form & Exact Fejér Sum-of-Squares Decomposition (`sec:outline`):** Confirmed $\widehat{{v}}_{{n,b}}^2 = n^{{-1}} X^\top (\Pi K \Pi) X$ equals the exact moving-block sum of squares $\frac{{1}}{{nb}}\sum_r (\sum_{{i\in[r,r+b-1]\cap[0,n-1]}} (X_i-\bar{{X}}_n))^2 \ge 0$ across rational test vectors, plus shift and ratio invariance.
2. **Studentization Linearization & Physical-Dependence Variance Bracket (`eq-ab-11`–`eq-ad-01`):** Verified $\sqrt{{Q}}-1-(Q-1)/2 = -(Q-1)^2/(2(1+\sqrt{{Q}})^2)$ across rational squares and inequalities (`T1`–`T2`), lag factorization $1+|i-j| \le (1+|i-k|)(1+|j-k|)$ (`T5`–`T6`), and stationary truncation $|\ell\tau^2-\mathrm{{Var}}(S_\ell)| \le M_0^2$ (`T8`–`T9`).
3. **Sharpness Baire Spectral Interval & Rank-1 Perturbation (`sec:lb`, `T11`–`T20`):** Verified Toeplitz eigenvalue containment $[(7/9)^2, (9/8)^2]$, zero-denominator reduction $\widetilde{{r}}_n \le 3r_n$, and Step-2 covariance $\ell^1/\ell^2$ difference formulas.
