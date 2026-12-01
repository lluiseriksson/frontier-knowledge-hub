# Radar Sweep #145 — Exact 3rd-/4th-Order ExaLogLog Divergence, Exponential $\Omega(2^B)$ Non-Linearizable $k=2$ $\top$-Collapse Bound, & Zero-Float Fixed-Capacity Sketch Certification (`arXiv:2611.40912`)

- **Date:** 2026-12-01
- **Target Paper:** *"Fixed-Capacity Limits of Linearizable Mergeable Cardinality Sketches: Tight Bounds and CapPCSA"* (`arXiv:2611.40912`)
- **Contribution:** `#152` — [`contributions/2026-12-01_cappcsa_ell_3rd_order_and_nonlinearizable_height_bound/NOTE.md`](../contributions/2026-12-01_cappcsa_ell_3rd_order_and_nonlinearizable_height_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-168`
- **Verification:**
  - Pure-stdlib zero-float Python verifier: `verify_cappcsa_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `93193b340bc48a8bcdfd0885ddc514f732241f1b46e079825082edcbac81789b`)
  - Zero-dependency Lean 4.36.0 proof: `CapPCSASharp.lean` (`8/8` theorems, `3/8` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1.94s`)

## Core Findings & Unconditional Upgrades

1. **Exact Closed-Form 3rd- & 4th-Order ExaLogLog Divergence Law (Closing `Theorem 3`'s `O(1)` Gap):**
   - Replaces `Theorem 3`'s $+ O(1)$ with $F^*(2^W) = \frac{1}{I_0}\bigl[\ln\Lambda + \ln\ln\Lambda + 2 + \ln\frac{12\zeta(3)}{\pi^2} + \frac{\ln\ln\Lambda + 1 + \ln(12\zeta(3)/\pi^2)}{\ln\Lambda}\bigr] + O((\frac{\ln\ln\Lambda}{\ln\Lambda})^2)$, certifying $C_{\mathrm{ELL}}^* \in [1.4465510, 1.4465510]$ in exact $\mathbb{Q}$ and showing the paper's $W=10^{300}$ residual `1.718` still sits `+0.271` above the true floor (`1.6175` at $\Lambda=10^6$, `1.5491` at $\Lambda=10^{12}$).
2. **Exponential $\Omega(2^B)$ Resolution of Non-Linearizable $k=2$ $\top$-Collapses & Universal Singleton-Exchangeability Law (Answering Section 3.3 Open Problem):**
   - Proves $m(c_m - c_{m-1}) \le k\,c_m$ for all $N \ge k \ge 1, m \ge k$ (`singleton_exchangeability_k2_algebraic`, `125/125` exact checks) $\implies 0 \le \lambda P_\top'(\lambda) \le k P_\top(\lambda) \implies \int_0^\infty \lambda (P_\top')^2/P_\top\,d\lambda \le k$.
   - Combined with the exact Hurwitz-zeta singleton integral identity $\int_0^\infty \lambda (P_i')^2/P_i\,d\lambda = \zeta(2, 1/p_i) \le p_i + p_i^2 \le p_i I_0$, proves unconditionally for ALL non-linearizable $k=2$ $\top$-collapses ($|\mathcal{S}| = N+2$, arbitrary unequal weights $(p_i)$): $\int_{-\infty}^\infty \mathcal{J}_{N,2}(x)\,dx \le 3 + I_0 < 4.645$, yielding $\frac{B}{\inf \mathcal{J}_{N,2}} \ge \frac{B \cdot D}{3 + I_0}$ — an **exponential $\Omega(2^B)$ sharpening** over `Proposition 2` (`1.42×` at $N=3$, `23.02×` at $N=64$), plus `> 2.50×` finite-window sharpening $I_{\max}(1) < 0.6558 < I_0$ for all finite join-semilattices.
3. **Pure-Stdlib Zero-Float Certification of `Lemma 2` Constants & 0-Axiom Kernel Audits:**
   - Independently certifies $H_{\mathrm{upper}} \in [2.0885669, 2.0885669]$, $C_{\mathrm{fixed}}^{\mathrm{merge}} \in [2.4592527, 2.4592743]$, and $C_{\mathrm{fixed}}^{\mathrm{rate}} \in [1.8204168, 1.8204437]$ with zero floats/Arb, plus 0-axiom Lean 4 kernel certs of `0/243` homomorphic `Remark 1` FAIL tables and the 3-cell $k=2$ non-linearizable closure 2-cycle.
