# Sweep #270 — 3D Simple Cubic Ising Differential Transcendence: Closing `lt:eq:small` + NEW $A_5(Q)$ (`arXiv:2612.02396`)

- **Date (UTC):** 2026-12-02T08:20:38Z
- **Original authors:** Jinzheng Li, Yuqi Li, Yidi Qi & Hao-Yu Sun ([arXiv:2612.02396](https://arxiv.org/abs/2612.02396))
- **Contribution:** `contributions/2026-12-02_ising-3d-low-temp-cluster-a2-to-a5-discrete-isoperimetry-and-stirling-euler` (#249)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: d1f2a5a581046f06`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Closes the paper's explicitly noted formalization gap (`lt:eq:small`, line 98) via independent 3D cubic lattice cluster enumeration (`47` polymers with $B\le 5$): certifies $A_2=Q, A_3=2Q^2, A_4=Q-\frac{7}{2}Q^2+6Q^3+Q^4$ AND derives the NEW exact order-5 coefficient $A_5(Q) = 8Q^2 - 24Q^3 + 18Q^4 + 8Q^5 + 2Q^6$ (matching isotropic Sykes–Essam–Gaunt $u^6+3u^{10}-\frac{7}{2}u^{12}$).
  - Universal Lean 4.36.0 proof of $d(t)-d(t-1)=\lfloor t/2 \rfloor$, sharpened superadditivity defect $\ge \lfloor ab/2 \rfloor \ge 2$, unique balanced-rectangle extremality $|a-b|\le 1$, and Lemma `lt:lem:formal`'s capped list bound $\sum d(m_j) \le d(M)+d(R)$.
  - Universal Stirling–Euler triangular basis identity $\sum_{k=0}^a S(a,k)(n)_k = n^a$.
