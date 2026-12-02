# Sweep #289 — Saturating Intrinsic Geometry Constraints of Quantum Codes (`arXiv:2612.02388`)

- **Date (UTC):** 2026-12-02T09:28:58Z
- **Original authors:** Yimin Lu & Xuzhihan Ding ([arXiv:2612.02388](https://arxiv.org/abs/2612.02388))
- **Contribution:** `contributions/2026-12-02_intrinsic-geometry-quantum-codes-capacity-landscape-and-f2-toric-css-audits` (#269)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: ce1524e4847087c0`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Universal Lean proofs of the rational intrinsic capacity intersection $(a_*(h), b_*(h))$ (`thm:capacity`), Ahlfors-$\beta$ CSS scaling saturation $k^{\beta-1}d^2=d^\beta=n^{\beta-1}$ (`thm:saturation`), uniform metric-doubling iteration (`eq:uniform-intrinsic-cover`), and 2D toric BPT saturation.
  - Exact $\mathbb{F}_2$ CSS verification of 2D (`L=2..5`, `k=2`) and 3D (`L=2..3`, `k=3`) toric codes (`H_X H_Z^T=0`, exact Gaussian rank, Ahlfors-2 check-graph BFS ball growth) and rational capacity landscapes for $\beta\in\{2,5/2,3,7/2,4,5,6\}$.
