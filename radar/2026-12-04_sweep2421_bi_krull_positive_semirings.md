# Sweep #2421 — Bi-Krull Positive Semirings & Dickson Two-Atom Obstruction for $S_{\sqrt{D}}$ (`arXiv:2611.38692`, 4,100 Milestone)

- **Source:** Aaditya Bilakanti, Felix Gotti, Amrit Kandasamy, Harold Polo, *On the bi-Krull property in positive semirings*, `arXiv:2611.38692` (`math.AC`).
- **Contribution:** [`contributions/2026-12-04_bi_krull_positive_semirings/NOTE.md`](../contributions/2026-12-04_bi_krull_positive_semirings/NOTE.md) (Contrib #2352, `OPP-2026-12-04-2444`, `LEM-2026-12-04-333315617`).
- **Key New Results:**
  1. **Dickson Two-Atom Multiple Obstruction for Transfer Krull Monoids:** For any transfer Krull monoid $(M,+)$ and fixed atom $a \in \mathcal{A}(M)$, $\{N \in \mathbb{N} : N a = u + v,\; u,v \in \mathcal{A}(M)\}$ is finite.
  2. **Non-Transfer-Krullness of All Totally Positive Real Quadratic Semirings $S_{\sqrt{D}}$ ($D \ge 2$ squarefree):** Every Pell solution $p_k^2 - D q_k^2 = 1$ yields two additive atoms $p_k \pm q_k \sqrt{D} \in \mathcal{A}_+(S_{\sqrt{D}})$ (proved via AM-HM/Cauchy-Schwarz $(x_1+x_2)(y_1+y_2) \ge 4 > 1$) summing to $2 p_k \cdot 1$, ruling out additive transfer-Krullness even when $S_{\sqrt{D}}^\bullet$ is factorial ($D=2,5,\dots$) — illuminating the paper's open Section 6.1 algebraic-rigidity question.
  3. **Constructive $\omega(1+\sqrt{2})=\infty$ Witnesses ($m_0=2..8$) & Full Kainrath/Ex 6.3/Prop 6.2 Verification.**
- **Verification:** Python `-W error` `ALL PASS` (`6 ms`, SHA-256 `fe0b3fe3ef74d5c40280234e15d3b9fe72308debcc0ba8d17c21be5bd40a2639`), Lean 4.36.0 `20/20` constructive (`0 sorry`, `0 warnings`, `0 Classical.choice`, **4,100 / 4,100 total**).
