# Sweep #259 — Difference Operator Method for Partitions under the Gelfand Measure (`arXiv:2611.41368`)

- **Date (UTC):** 2026-12-02T07:12:25Z
- **Original authors:** Guo-Niu Han & Huan Xiong ([arXiv:2611.41368](https://arxiv.org/abs/2611.41368))
- **Contribution:** `contributions/2026-12-02_gelfand-diff-operator-boundary-telescoping-removable-corners-and-derivative-integrality` (#238)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: db7efd6edf2df283`; Lean 4.36.0 `4/4`, `0 Classical.choice`, `1` axiom-free):**
  - Universal boundary-run telescoping proof of $D(|Y(\lambda)|)=1$ and $D^2(|\lambda|)=2, D^3(|\lambda|)=0$ on all of Young's lattice.
  - Exact removable-corner identity $\sum_{\lambda\vdash n} f^\lambda |Y(\lambda)| = n I_{n-1}$ ($P_{|Y|}(x)=x$) and involution EGF identity.
  - Exhaustive $n=0\dots 8$ Young's lattice verification, exact $P_{C_2}(x)=x^2+\frac{4}{3}x^3+\frac{1}{2}x^4$ & $P_{\mathcal{H}_1}(x)=x+4x^2+\frac{10}{3}x^3+\frac{3}{2}x^4$ with integer derivatives.
