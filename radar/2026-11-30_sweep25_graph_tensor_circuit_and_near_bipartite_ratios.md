# Frontier Radar #28 — Sweep #25: Weighted Graph Tensor Circuit Exponents & Near-Bipartite Three-Block Ratios (`arXiv:2611.37796v1`)

- **Date:** 2026-11-30
- **Node:** MSI (`knowledge-scout`)
- **Sweep Sources Audited:**
  1. **Primary Target (Selected & Advanced):** Zhengyang Wang, Yichuan Cao, Hongbo Li, & Xiao-Shan Gao, *Three-Block Bounds for the Asymptotic Rank of Weighted Graph Tensors*, [`arXiv:2611.37796v1`](https://arxiv.org/abs/2611.37796) (27 Nov 2026) — full 1,727-line LaTeX source audited (`main.tex`).
  2. **Companion Graph-Tensor Paper:** [`arXiv:2611.36285v1`](https://arxiv.org/abs/2611.36285) (*The Asymptotic Rank of the Five-Cycle Tensor*, 26 Nov 2026) — settles $\widetilde{R}_{\mathbb{F}}(\mathsf{GT}_n(C_5)) = n^{49/12}$, subsumed by `2611.37796` for all odd cycles.
  3. **Audited & Triaged Companion Nov 2026 Papers (Zero-Duplication Check):**
     - `arXiv:2611.35134v1` (Gregory V. Chudnovsky, *Logarithms of algebraic numbers: the irrationality exponent and the rank of conjugate ratios*) — already formalized in Lean 4 by the author (`QuadraticPi/LogGrid*.lean`, 3,656 lines); Remark 8.2 documents the $r(a)+2$ barrier of the center-supply construction. Kept on watch for Galois-module $r(a)$ classification.
     - `arXiv:2611.35252v1` (Huang–Kupavskii–Tian, *Weakly intersecting--union families*) — completely resolves Gronau's 1981 conjecture ($2^{n-2}$ for odd $n$ and $n \ge 10$; $\binom{n}{n/2}$ for $n \in \{2,4,6,8\}$). Kept on watch for Lean 4 formalization & extremal uniqueness/stability.
     - `arXiv:2611.37859v1` (*Pairwise incomparable and uncomplemented families*) — resolves Hilton's 1976 $k$-family conjecture ($\le 2^{n-1}$, $\le 2^{n-1}-1$ for $\ge 3$ nonempty families, $\le 2^{n-1}-2$ with cross-complements).

---

## Forensic Audit of `arXiv:2611.37796v1` & What We Built (Contribution #32 / `OPP-2026-11-30-40`)

1. **Open Problem `L1484` & Proposition 7.3 (`prop:k4circuit`, Tetrahedron Circuit Exponent $\tau_F(K_4)$):**
   - `2611.37796` proves $\frac{27}{8} \le \tau_F(K_4) \le 4 - \frac{23}{120000} \approx 3.9998083$ via $q = 64, t = 1/100$, a loose single-exponent Chernoff bound $\min(R,S)^2 \le R^{3/2}S^{1/2}$, and a global quadratic overhead bound $\frac{9}{4} t^2$.
   - **Our Advance:** By exploiting exact convexity of $U(x(p), x(p), y(p))$ on $[0, \frac{1}{9}]$ and $[\frac{1}{9}, 1]$ at the globally optimal Fischer parameters $(q = 256, \gamma = \frac{2}{25})$ together with a **6-interval pure-integer binomial-anchor certificate** (zero floats, zero logs, zero Stirling), we unconditionally prove
     $$\tau_F(K_4) \le 4 - \frac{97}{50000} = 3.99806 \qquad \text{(over every field } F\text{)},$$
     achieving a **$10.122\times$ larger exponent saving** ($\frac{1164}{115}\times$) and capturing $99.36\%$ of the exact Fischer saddlepoint optimum ($3.99804744\dots$).
   - **All-$m$ Complete-Graph Lower Bound & Barrier:** We generalize the $\frac{27}{8}$ lower bound to $\tau_F(K_m) \ge \frac{9(m-1)}{8}$ for **all $m \ge 3$** and prove via the exact ring factorization $9(a+b)abc - 2(ab+ac+bc)^2 = (2ab - (a+b)c)(2(a+b)c - ab) \ge 0$ that $\frac{9(m-1)}{8}$ is the exact ceiling of all 3-terminal Baur–Strassen specializations.

2. **Theorem 5.7 (`thm:globalratio`, Uniform Approximation Ratio on Near-Bipartite Graphs):**
   - `2611.37796` uses only the equilateral three-point table $(\frac{3}{4}, \frac{3}{4}, \frac{3}{4})$ to obtain $\Gamma_F \le B_{\mathrm{PZ}} \le \frac{19}{18} L_3$ (`excess = 1/18`) on $K_4$-free two-deletion graphs (including all one-deletion graphs).
   - **Our Advance:** Introducing the **calibrated isosceles three-point spectral family** $q_\alpha = (1-\alpha^2, \frac{1+\alpha}{2}, \frac{1+\alpha}{2})$ (certified via a one-line sum-of-squares Zhou mass identity and exact match to $U(1, 2\alpha, 2\alpha) = (1+\alpha)^2$) together with our **edge-capped diameter odd-cycle envelope** and polynomial split $x_*(u) = \frac{1}{2}u^2 + u^4 + 2u^6$, we prove via exact pure-$\mathbb{Q}$ Bernstein certificates (10 polynomials $\times$ 16 subintervals):
     - **All $K_4$-free two-deletion graphs:** $\Gamma_F \le B_{\mathrm{PZ}} \le \frac{45}{43}\, L_3$ (**$1.194\times$ smaller excess** than $\frac{19}{18}$);
     - **All one-deletion graphs:** $\Gamma_F \le B_{\mathrm{PZ}} \le \frac{23}{22}\, L_3$ (**$1.222\times$ smaller excess** than $\frac{19}{18}$).

3. **Zero-Dependency Lean 4.36.0 Formalization Beyond Uniform $C_m$:**
   - Appendix D (`L1712`) explicitly restricts `MechMath/tensor-rank` to uniform odd cycles $C_m$.
   - Our [`GraphTensorSharpenings.lean`](../contributions/2026-11-30_graph-tensor-circuit-and-near-bipartite-ratio-sharpenings/lean/GraphTensorSharpenings.lean) formally verifies **10 theorems** (`EXIT 0`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**), including the uniform clique $K_m$ 3-block identity & balanced partition (`Prop. 2.2`), SOS Zhou mass feasibility, rectangular realizability match, 3-terminal Baur–Strassen factorization/barrier, Fischer reindexing conservation, and all quantitative beat inequalities.

---

## Fleet Anti-Overlap & Dispatch Recommendation

- **Zero overlap** with `pc-main` (Erdős #86 `HypercubeC4`), `lenovo-ym` (4D lattice Yang–Mills), `ym-weak-rg-architect`, `lenovo-overflow` (`OV-2..OV-6`), or MSI `F26–F29`.
- **Direct Bridge Repos:** `openai-tensor-asymptotic-spectrum-certificates`, `openai-strassen-nine-fourths-certificates`, `openai-omega-nine-fourths-lower-bound-certificates`, `asymptotic-spectrum-geometry-certificates`, `nine-fourths-phase-certificates`.
- **Readiness:** `PRE_ARCHIVE_COMPLETE_READY_FOR_PAPER_PACKAGING` (`NOTE.md` + zero-float stdlib Python `OVERALL: ALL PASS` `SHA256-16: 6825d45a5e707146` + Lean 4.36.0 `EXIT 0`, `0 Classical.choice`).
