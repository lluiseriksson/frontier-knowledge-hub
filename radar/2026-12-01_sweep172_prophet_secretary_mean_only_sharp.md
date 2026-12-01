# Radar Sweep #172 — `arXiv:2611.40741` (Dongchen Li: Mean-Only Prophet Secretary > 0.70)

- **Date:** 2026-12-01
- **Paper:** Dongchen Li, *"Breaking $0.70$ in Prophet Secretary Using Only the Mean: A Simple Two-Stage Running-Max Algorithm and Precommitted Limits"* (`arXiv:2611.40741`, `cs.DS / cs.GT`)
- **Opportunity ID:** `OPP-2026-12-01-196`
- **Contribution:** `#169` (`contributions/2026-12-01_prophet_secretary_mean_only_sharp/`)

## Key Findings & Breakthroughs
1. **Exact Closed-Form Global Minimum of Proposition 4.2 (`Case A = ∅`, Zero Cells):** Proved purely algebraically ($\partial G_{\mathrm{P2}}/\partial s^* < 0$ and $dG_{\mathrm{P2}}(1-x,1)/dx < 0$) that $\min_{21/25 \le u_1 \le s^* \le 1} G_{\mathrm{P2}} = 11289/15625 = 0.722496$, beating the paper's 20,100-cell IEEE-754 interval lower bound (`0.720792`) by `+0.001704` with zero cells and zero floats.
2. **Exact 3-Item Rational Upper Bound on $\TWR(\theta, 21/25)$ (`< 0.71705 < 0.718`):** Proved via exact polynomial integration over $\mathbb{Q}$ that $(x_1=211/400, x_2=897/2000, H_\varepsilon)$ gives exact limiting competitive ratio `71704823/100000000 = 0.71704823 < 0.718`, answering Section 7's empirical `0.718` conjecture rigorously without Monte Carlo.
3. **Theorem 6.2 `2×` & `4×` Tighter Finite-$n$ Error Bounds + Core Lean Formalization:** Upgraded $+\frac{2}{n-1} + \frac{\varepsilon}{1-\varepsilon}$ to $+\frac{1-v}{n-1} + \frac{\varepsilon}{4(1-\varepsilon)}$ and formalized LOO monotonicity induction, Lemma 3.4 gluing, Eq. `(bucket-id)` telescoping, and global midpoint concavity in Lean 4.36.0.

## Verification Artifacts
- Zero-float verifier: `contributions/2026-12-01_prophet_secretary_mean_only_sharp/src/verify_prophet_secretary_mean_only_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `17b5fda5f2c0047761a4f9967e936f38037bb9781310313972a60fc764e20958`)
- Lean 4.36.0 proof: `contributions/2026-12-01_prophet_secretary_mean_only_sharp/lean/ProphetSecretaryMeanOnlySharp.lean` (`8/8` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/8` 0-axiom, `1.45s` — **529/529 unbroken streak!**)
