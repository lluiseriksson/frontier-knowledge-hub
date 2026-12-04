# arXiv:2612.05731 — A Mechanical Proof of Stirling's Approximation in ACL2(r) (Cycle #352 · 6,000-Theorem Milestone)

- **Paper:** *A Mechanical Proof of Stirling's Approximation in ACL2(r)* (`arXiv:2612.05731`, `cs.LO`, Ruben Gamboa — Formalizing 100 Theorems #90)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #352 (**6,000 / 6,000 Lean Theorems Milestone**)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float `Fraction` + outward `10^36` interval verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Trapezoidal Error Integrand, Antiderivative & Euler–Maclaurin Bounds (`Sec 2–3`):**
   - Verified the ACL2(r) exact factorization $\frac{1}{2}(x - (i+\frac{1}{2}))^2 - \frac{1}{8} = \frac{1}{2}(x - i)(x - i - 1) \in [-\frac{1}{8}, 0]$ on $[i, i+1]$ (`45` grid checks), the FTC antiderivative derivative $F_i'(x) = \frac{-(x-i)(x-i-1)}{2x^2}$, and exact $E_{\mathrm{step}}(i) = \sum_{k=1}^{\infty} \frac{1}{(2k+1)(2i+1)^{2k}} \in \left(\frac{1}{12(i+1)^2}, \frac{1}{12i^2}\right)$ across $n = 2..25$.
   - Verified `ln-trapezoid-approximation-error-gross-bounds` ($0 < E(1, n) \le \frac{1}{12}\text{Basel}(1, n) < \frac{1}{6}$), `factorial-as-stirling-term-lemma` (`n! = n^n e^{-n} \sqrt{n} \exp(1 - E(1, n))`) for every $n = 2..25$ via `10^{36}`-scale outward rational intervals, and the $n = 10$ finite Stirling relative accuracy envelope $(n! / (\sqrt{2\pi n}(n/e)^n))^2 \in (1, 1 + 1/59)$.
   - Flagged minor TeX subscript typo at `stirling.tex` line 519 (`\sum_{i-1}^{n-1}` vs intended `i=1` used in line 526).

2. **Wallis Product, Double Factorials & `lemma-17` Constant Identification (`Sec 4–5`):**
   - Verified `wallis-product-lemma-1`, `wallis-product-as-fraction`, `wallis-denominator-as-!!`, double-factorial identity $2^n n! (2n-1)!! = (2n)!$, and finite Wallis squeeze $\frac{2n}{2n+1}\frac{\pi}{2} < P_n < \frac{\pi}{2}$ across $n = 1..30$ using pure-`Fraction` Machin bounds (`pi` to `>10` exact decimal digits).
   - Verified ACL2(r) `lemma-17` linking $\frac{S(n)^4}{S(2n)^2} \cdot \frac{n}{2(2n+1)} = P_n$ and finite $S(20)^2 \to 2\pi$ convergence (`< 0.5%` gap).

## Artifacts
- Zero-float Python verifier: [`verify_stirling_acl2r.py`](verify_stirling_acl2r.py)
- Deterministic JSON certificate: [`cert_stirling_acl2r.json`](cert_stirling_acl2r.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`StirlingAcl2r.lean`](StirlingAcl2r.lean)
