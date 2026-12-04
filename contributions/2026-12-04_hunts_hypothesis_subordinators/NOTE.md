# arXiv:2612.04954 — Hunt's Hypothesis for Subordinators Between Two Powers and for Independent Sums

- **Paper:** *Hunt's hypothesis for subordinators between two powers and for independent sums* (`arXiv:2612.04954`, `math.PR`, Wei Sun)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #350
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float atomic phase-recovery + two-power tower + mixed-radix last-digit cancellation + $P_0(\alpha)$ optimization + Fourier energy multiplier & reflection verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Atomic Phase-Recovery Subordinator (`Section sec:atomic`):**
   - Verified the iterated squaring tower $a_1 = 2$, $a_{n+1} = a_n^2$ up to $a_6 = 2^{32}$, confirming prefix divisibility $a_{k+1} \mid a_n$ for all $k < n$, exact tail bound $a_n \sum_{k>n} a_k^{-1} \le 2/a_n$, and finite first moment $\sum a_n^{-1} < 1$.

2. **Two-Power Parameters & Smooth Bump Tower (`Theorem th:pair`, `eq:ty:choice`, `eq:ty:seq`, `Lemma l:cancel`):**
   - Verified `eq:ty:choice` across prescribed pairs $(\alpha, \beta) \in \{(1/3, 2/3), (1/2, 3/4), (2/5, 3/5)\}$ with explicit rational parameters $(h, w, u, v, K)$, constructed multi-level powers-of-two sequences $(b_n, m_n, q_n, L_n, d_n, x_n, A_n)$ satisfying $\frac{1}{2}m_n^w \le q_{n+1}/q_n \le 2m_n^w$, $q_{n+1}/q_n > 4L_n$, and telescoping sum $\sum_{n=1}^N A_n x_n = d_1 - d_{N+1}$.
   - Verified mixed-radix digit-uniqueness (`128` states on $m = (4, 4, 8)$) and the `Lemma l:cancel` squared-weight bound $W_n(k) \le \frac{4\pi^2}{3}\delta^2$.

3. **Logarithmic Thresholds & Rao Test Sharpness (`Theorem th:logs`, `eq:lo:optimized`):**
   - Verified the exact optimized threshold $P_0(\alpha) = \frac{(1+\alpha)[2 + \frac{3}{2}\alpha + \max\{4+\frac{1}{2}\alpha, (1/\alpha - 1)(2+\frac{1}{2}\alpha)\}] + 1}{\alpha}$ (`P_0(1/2) = 23`, `P_0(1/3) = 91/3`) and verified strict feasibility of all 6 parameter constraints `(3s > D+1, D - a\alpha > s+1, G_0 > 2a+s+1, G_0 > 3a+1, K > a+s, \alpha P > (1+\alpha)(D+G_0)+1)` for $(\alpha=1/2, P=24)$ and $(\alpha=1/3, P=32)$.

4. **Energy Multiplier Bounds & Prescribed-Asymmetry Two-Sided Processes (`Proposition p:witness`, `Lemma l:theta`, `Corollary c:ratio`):**
   - Proved and checked across rational grids of $(a, b, q, \theta)$ the exact kernel comparisons $\min(q, q^{-1}) K_1 \le K_q \le \max(q, q^{-1}) K_1$ and $K_q^Y \le K_q^{Y^\theta} \le \theta^{-2} K_q^Y$, as well as the ratio identity $\frac{(1+\theta)/2}{(1-\theta)/2} = r$ for $\theta = (r-1)/(r+1)$.

## Artifacts
- Zero-float Python verifier: [`verify_hunts_hypothesis_subordinators.py`](verify_hunts_hypothesis_subordinators.py)
- Deterministic JSON certificate: [`cert_hunts_hypothesis_subordinators.json`](cert_hunts_hypothesis_subordinators.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`HuntsHypothesisSubordinators.lean`](HuntsHypothesisSubordinators.lean)
