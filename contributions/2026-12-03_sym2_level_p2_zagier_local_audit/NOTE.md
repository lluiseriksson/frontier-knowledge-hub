# Local Exponential Sums, Constructive Hensel Lifting & Uniform Zagier Euler-Factor Bounds for Level $p^2$ Symmetric Square Moments (`arXiv:2612.01772`)

- **Target paper:** Zhiwei Liu (Shandong University), *Twisted moment of symmetric square $L$-functions of level $p^2$*, `arXiv:2612.01772` (`math.NT`).
- **Date:** 2026-12-03
- **Running total:** **3,260 / 3,260** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Executive Summary & Original Mathematical Contributions

Liu resolves the remaining $\nu = 2$ case of Balkanova's prime-power depth-aspect twisted first moment of $L(1/2, \operatorname{sym}^2 f)$ for $f \in H_{2k}^*(p^2)$ ($2 < 2k < 12$, $(l, p) = 1$), achieving an asymptotic formula with error $O(l^{1/2 + 2\theta + \varepsilon} p^{-3/2})$ ($\theta = 1/6$, maximal twist length $p^{9/8 - \varepsilon}$ unconditionally and $p^{3/2 - \varepsilon}$ under Lindelöf).

We verify every local arithmetic, exponential-sum, Zagier Euler-factor, and exponent-domination pillar zero-float over $\mathbb{Z}/\mathbb{Q}(\sqrt{p})$ and formalize **20 theorems** in Lean 4.36.0 (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free `[]`), delivering three concrete sharpenings and constructive upgrades:

1. **Constructive 1-Step Hensel–Newton Lift & Exact Complete-the-Square Bijection (`Lemma 4.4`, `Theorems 1–7`):**
   - Formalized the exact identity $(2 p^2 c + n)^2 - (n^2 - 4 p^2 l^2) = 4 p^2 (p^2 c^2 + n c + l^2)$ (`Theorem 1`), exact 2-to-1 lift $\bmod 2b \to \bmod 4b$ (`Theorem 2`), parity forcing $2 \mid (x - n)$ (`Theorem 3`), and verified the explicit bijection $\phi(c) = 2 p^2 c + n \bmod 2q_1$ + direct Ramanujan-sum identity $\mathfrak{S}_{q_1} = q_1 \nu_{q_1}(n^2 - 4 p^2 l^2)$ across `532` coprime $(p, l, n, q_1)$ tuples (odd and even $q_1$).
   - Replaced the abstract invocation of Hensel's Lemma in `Lemma 4.4` with an explicit constructive Newton lift $c' = c - u \cdot f(c)$ (`Theorem 5`, zero axiom of choice) plus the derivative factorization $f(c_1) - f(c_2) = (c_1 - c_2)(n + p^2(c_1 + c_2))$ (`Theorem 6`), proving $\mathfrak{S}_{p^{\alpha+1}} = -p$ if $(\alpha = 0 \land p \mid n)$ else $0$ (`Theorem 7`, audited on `120` Ramanujan sums + `24` 6-step lifts to $p^6$).

2. **NEW Uniform Strict Lower Bound Theorem on Inverse Zagier Local Euler Factors (`Theorems 8–14`):**
   - Verified `Lemmas 2.10–2.13` directly by brute-force root counting across `n = 0`, unramified $\alpha = 0$, even $\alpha = 2m$, and odd $\alpha = 2m + 1$ (noting that `Lemma 2.10` implicitly requires discriminant $n \equiv 0, 1 \pmod 4$, as holds for $D = m^2 - 4p^2 l^2$; for $n \equiv 2, 3 \pmod 4$, $\rho_q(n) = 0$ identically).
   - Proved exact finite-polynomial truncation $\nu_{p^\gamma}(D) = 0$ for all $\gamma \ge \alpha + 2$ (`Theorem 9`), and proved the exact $\mathbb{Q}(\sqrt{p})$ identity simplifying Liu's `Eq. (2.16)` to $P_{2m, \chi}(p^{-1/2}) = 1 + m(1 - p^{-1}) + \chi p^{-1/2}$ (`Theorem 11`) and `Eq. (2.17)` to $(m + 1)(1 - p^{-1})$ (`Theorem 12`).
   - **Sharpening of Liu Lines 813 & 820 (`Theorems 13–14`):** For EVERY odd prime $p \ge 3$, $(p - 1)^2 > p \iff 1 - 1/p > 1/\sqrt{p}$, which proves that for ALL nonzero $D$ with $v_p(D) \ge 2$, the local Zagier factor at $s = 1/2$ satisfies the uniform strict bound
     $$P_D(p^{-1/2}) \ge 2 - \frac{1}{p} - \frac{1}{\sqrt{p}} > 1 \implies 0 < \left(\sum_{\gamma \ge 0} \frac{\nu_{p^\gamma}(D)}{p^{\gamma/2}}\right)^{-1} < \mathbf{1}$$
     (replacing the implicit $O(1)$ constant with the explicit universal bound $< 1$, worst-case $\frac{3}{5 - \sqrt{3}} \approx 0.918$ at $p = 3, \alpha = 2, \chi = -1$)!

3. **Zero-Float Audit of Royer's Kloosterman Vanishing, Twist Length & Section 6 Assembly (`Theorems 15–20`):**
   - Proved the coset-invariance core of `Lemma 2.3` (`Theorem 15`, verified on `100` unit cosets mod $p^2 m$ where $a + k(c/p)$ leaves $m a \bmod c$ fixed while $n \overline{a}$ sweeps a complete $p$-th root-of-unity sum $= 0$).
   - Certified `Remark 1.3` twist-length exponents $\mathcal{L}(1/6) = p^{9/8 - \varepsilon}$, $\mathcal{L}(0) = p^{3/2 - \varepsilon}$ (`Theorem 16`), Section 6 error domination $5/2 - 2\theta > 3/2$ for all $\theta < 1/2$ (`Theorem 17`), Rouymi prefactor $\frac{1}{2} < 1 - \frac{1}{p - p^{-1}} < 1$ (`Theorem 18`), Mellin–Barnes strip non-emptiness (`Theorem 19`), and `Lemma 4.10` central-point residue cancellation $f_{2,=}(1/2) = \frac{\log p}{p^{3/2} l^{1/2}}$ (`Theorem 20`).

## Verification Summary

| Component | Command / Tool | Result | Metrics / Fingerprint |
|---|---|---|---|
| Pure-Python Zero-Float Verifier | `python -W error src/verify_sym2_level_p2_zagier_local_audit.py` | **ALL PASS** (`PY_EXIT=0`) | `43 ms`, `532` bijections/$\mathfrak{S}_{q_1}$, `120` $\mathfrak{S}_{p^{\alpha+1}}$, `24` Hensel lifts, `100` Royer cosets, `96` Zagier checks, `99` strict bounds, SHA-256 `5db6dd405864fa57ce502567751d037bc377cafd334fbf028bf9f964c97883a9` |
| Lean 4.36.0 Formal Proof | `lean -DwarningAsError=true lean/Sym2LevelP2ZagierLocalAudit.lean` | **20/20 PASS** (`LEAN_EXIT=0`) | `2.29 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free `[]` |

## Files

- Verifier: `src/verify_sym2_level_p2_zagier_local_audit.py`
- Certificate: `certificates/sym2_level_p2_zagier_local_audit_cert.json`
- Lean 4.36.0 Proof: `lean/Sym2LevelP2ZagierLocalAudit.lean`
