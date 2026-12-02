# Cycle #145 — Fractional Hardy–Littlewood Maximal Operator on Finite Directed Graphs (`arXiv:2612.00894`): Unified $2\times 2$ Spectral Theorem, Exact Rayleigh SOS Identities, and 5 Forensic Refutations & Repairs

- **Source paper:** Shengzhe Lu & Fayou Zhao, *"Sharp constants and extremal functions for the fractional Hardy-Littlewood maximal operator on finite directed graphs"*, `arXiv:2612.00894` (`math.CO`).
- **Contribution directory:** `contributions/2026-12-02_directed_fractional_hl_maximal_sharp/`
- **Verifier (`python -W error`, zero floats):** `src/verify_directed_fractional_hl_maximal_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `0830bfc8ce79106c47250073ae7595aa6b07796717e0c3231ea6bba959d19784`, certificate in `certificates/directed_fractional_hl_maximal_sharp_cert.json`).
- **Lean 4.36.0 formalization (`-DwarningAsError=true`):** `lean/DirectedFractionalHLMaximalSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `2.61s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `7` axiom-free).

---

## Key Unifications & Forensic Repairs Beyond `arXiv:2612.00894`

### 1. Unified $2\times 2$ Spectral Theorem & Exact Sum-of-Squares Rayleigh Identities (All $n \ge 2$)
For ALL $n \ge 2$ (extending the paper's $n \ge 3$) and $0 \le \alpha < 1$, **both** $\|M_{\alpha, \overrightarrow{S_{I,n}}}\|_{\ell^2\to\ell^2}^2$ ($c = 2^{2\alpha-2}$) and $\|M_{\alpha, \overrightarrow{S_{O,n}}}\|_{\ell^2\to\ell^2}^2$ ($c = n^{2\alpha-2}$) are governed by the **exact same** quadratic characteristic polynomial (Lean Theorems 1–9):
$$\lambda^2 - (1 + nc)\lambda + c = 0 \implies \lambda_{\max}(c, n) = \frac{1 + nc + \sqrt{(1+nc)^2 - 4c}}{2},$$
with one-line exact sum-of-squares Rayleigh identities proving simultaneously the sharp upper bound AND exact extremizers:
$$(\lambda - c)\bigl(\lambda\|f\|_2^2 - \|M_{\alpha, \overrightarrow{S_{I,n}}} f\|_2^2\bigr) = (n-1)\bigl(c a - (\lambda-c) b\bigr)^2, \qquad t_{\mathrm{true}} = \frac{\lambda - c}{c},$$
$$(\lambda - c)\bigl(\lambda\|f\|_2^2 - \|M_{\alpha, \overrightarrow{S_{O,n}}} f\|_2^2\bigr) = \bigl((\lambda-c) a - (n-1)c b\bigr)^2, \qquad y_{\mathrm{true}} = \frac{(n-1)c}{\lambda - c}.$$
- **Exact duality law:** whenever $c_I = c_O$, $t_{\mathrm{true}} \cdot y_{\mathrm{true}} = n - 1$ and the norms coincide — e.g. $\|M_{0, \overrightarrow{S_{I,4}}}\|_{\ell^2\to\ell^2} = \|M_{1/2, \overrightarrow{S_{O,4}}}\|_{\ell^2\to\ell^2} = \frac{1+\sqrt{3}}{2}$ (Lean Theorem 15), and at $n = 2, \alpha = 0$ the exact norm is $\phi / \sqrt{2}$ (Lean Theorem 16).
- **Strict spectral gap below Theorem 2.3(iii)'s upper bound:** $(1 + nc - \lambda)\lambda = c > 0 \implies \lambda_{\max}(c, n) < 1 + nc$ strictly (Lean Theorem 10).

### 2. Five Forensic Refutations & Repairs Certified Without Floats
1. **Error #1 — Theorem 2.5 (line 777) omits `^{1/2}`:** states $\|M\|_{\ell^2\to\ell^2} = \lambda_{\max}$ instead of $\lambda_{\max}^{1/2}$. At $n = 3, \alpha = 0$, the stated value $(7 + \sqrt{33})/8$ satisfies $((7+\sqrt{33})/8)^2 > 2$ (`6468 > 2116`, Lean Theorem 11), violating Theorem 2.2(iii)'s own upper bound $\sqrt{2}$!
2. **Error #2 — Proof of Theorem 2.5 (line 816) has a wrong minus sign in $t$:** writes $(n - 2^{2-2\alpha} - 2)^2$ instead of $(n + 2^{2-2\alpha} - 2)^2$. At $n = 4, \alpha = 0$ ($c = 1/4$), line 816 produces the exact integer $t_{\mathrm{paper}} = 5$, whose Rayleigh quotient is $13/7 < 1 + \sqrt{3}/2 = \lambda_{\max}$ (`144 < 147`, Lean Theorem 12) — strictly suboptimal!
3. **Error #3 — Theorem 2.7 (line 941) has TWO bugs in its statement:** omits `+1` in the numerator AND writes $n^{2\alpha+1}$ instead of $n^{2\alpha-1}$ inside the radical. At $n = 3, \alpha = 0$, it yields $\|M\|^2 = (1 + 2\sqrt{35})/6 > 4/3$ (`140 > 49`, Lean Theorem 13), violating Theorem 2.3(iii)'s own upper bound $4/3$ (true value is $(2 + \sqrt{3})/3 < 4/3$).
4. **Error #4 — Proof of Theorem 2.6 (lines 823 & 922–934) fails for $0 < p < 1$:** applies Hölder's inequality $\sum_{j=2}^n f(j) \le (n-1)^{1-1/p}(\sum f(j)^p)^{1/p}$, which **reverses** for $0 < p < 1$. At $n = 3, \alpha = 0, p = 1/2$, $f = \delta_2 = (0,1,0)$ has $Mf(1) = 1/3$ and $\|Mf\|_{1/2}^{1/2} = 1 + 1/\sqrt{3}$, whereas the proof's symmetrization $\tilde{f} = (0, 1/4, 1/4)$ gives $M\tilde{f}(1) = 1/6 < 1/3$ and $\|M\tilde{f}\|_{1/2}^{1/2} = 1 + 1/\sqrt{6} < 1 + 1/\sqrt{3}$ (Lean Theorem 14). The statement survives for $0 < p < 1$ only via $f = \delta_2$, not leaf symmetrization.
5. **Error #5 — Proof of Theorem 2.1(i) (line 327) & `eq2665` (line 442):** line 327 falsely claims $M_{\alpha,\vec{G}}\delta_1(j) \ge n^{\alpha-1}$ for all $j \neq 1$ (ignoring unreachable vertices where $M\delta_1(j)=0$), and `eq2665` omits `^{1/q}`. Exhaustive zero-float verification of ALL **20** weakly connected oriented graphs on $n=3$ (also certified axiom-free in Lean Theorem 20!) and ALL **624** on $n=4$ confirms uniqueness of $\overrightarrow{S_{O,n}}$ and $\overrightarrow{S_{I,n}}$, and we supply the gap-free repaired proof via in-degree reachability counting (Lean Theorem 19).
