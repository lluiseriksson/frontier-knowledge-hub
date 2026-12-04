# arXiv:2612.05835 — New Perspectives on Depth-2 Linear Circuits

- **Paper:** *New Perspectives on Depth-2 Linear Circuits* (`arXiv:2612.05835`, `cs.CC` / `cs.DS`)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #348
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float rational Taylor + $\mathbb{Q}(\sqrt{5})$ + dual reciprocal + staircase wrapper + seed matrix verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Disjointness Matrix $R_1$, Orthogonal Vectors, & Depth-4 Bounds (`Theorem thm:star`, `Theorem thm:r1-bounds`, `Corollaries cor:ov, cor:depth4`, `Lemma lem:r1-reciprocal`):**
   - Verified the Kronecker power $R_1^{\otimes n}$ ($n = 1..4$) triangle block support ($p + q \le 1$) and exact $\mathrm{PAR}$ two-counter inner-product evaluation matching $\sum_{\ell} (\mathbf{x}_i)_\ell (\mathbf{y}_j)_\ell = 0$.
   - Isolated the unique root $\mathsf{d}_\delta > 0$ of $\mathsf{d}_\delta \tanh \mathsf{d}_\delta = 1$ using exact rational Taylor bounds in `Fraction` (`0` floats), certifying $\mathsf{d}_\delta \in (1.199678, 1.199679) < 1.2$, $s_\delta = 1 - \mathsf{d}_\delta^{-2} \in (0.305183, 0.305184)$, $\log_2 \mathsf{d}_\delta \in (0.2626480, 0.2626481) < 1/3$, and $\log_2(\sqrt{2} + \operatorname{arsinh} 1) \in (1.1988632, 1.1988633)$ ($2^{\mathsf{S}_\star} \in (2.29558, 2.29559) < 2.296$).
   - Verified `Lemma lem:r1-reciprocal` ($T_\nu(\mu) + T_{1/\nu}(\mu) \ge 2\mu$) via its exact quotient transform $\frac{X_\nu - Y_\nu}{X_\nu + Y_\nu}$ and convexity condition $X_\nu X_{1/\nu} \ge Y_\nu Y_{1/\nu}$ across $0 < \mathsf{b} \le \mathsf{a} < 1$, plus `Lemma lem:r1-g` algebraic identities.

2. **Exact Integer Half-Stars Circuits for Partial Match & Subset Sum (`Theorem thm:pm-halfstars`, `Proposition prop:pm-wrapper`, `Theorem thm:ss-main`):**
   - Verified item (b) of `Theorem thm:pm-halfstars`: $(l, r) = (200937/10^7, 4795863/10^7)$ has exact excess $\xi = 1/6250$ ($l + r = \frac{1}{2} - 2\xi$), exact crossing tilts $\tau_- = 4795863/14594926$ (against $(1,0)$) and $\tau_+ = 204137/405074$ (against $(0, 1/2)$), nonnegative `eq:pm-orientation` orientation sums at both tilts using $(61/50, 11/150, 1/23)$ and $(31/25, 1/22, 3/95)$, and verified the wrapper upper bound $\le \tau l + (1-\tau)r$ in `Fraction` rational bounds with margin $> 5.5 \times 10^{-8}$.
   - Verified item (c): $(0.022604, 0.477004)$ gives exact $\xi = 49/250000$, yielding Subset Sum exponent $\frac{1}{2} - \frac{\xi}{9} = \frac{1124951}{2250000} = 0.499978\overline{2} < 0.49998$.

3. **Generalized Subset Sum Interval Secant Formula (`Theorem thm:gss-secant`):**
   - Verified exact algebraic evaluations $B_1 = (1 + 2\sec(\pi/3))/3 = 5/3$ for Equal Subset Sum $C = [-1:1]$ (`[Ye26two]`) and exact quadratic closed form $B_2 = \frac{1 + 2(\sec(\pi/5) + \sec(2\pi/5))}{5} = \frac{1 + 4\sqrt{5}}{5} \in (1.9888, 1.9889) < \sqrt{5}$ for $C = [-2:2]$.

## Artifacts
- Zero-float Python verifier: [`verify_depth2_linear_circuits.py`](verify_depth2_linear_circuits.py)
- Deterministic JSON certificate: [`cert_depth2_linear_circuits.json`](cert_depth2_linear_circuits.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`Depth2LinearCircuits.lean`](Depth2LinearCircuits.lean)
