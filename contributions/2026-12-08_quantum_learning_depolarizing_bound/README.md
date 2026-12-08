# Cycle #2007 — Noise-Robust Quantum Learning & Depolarizing Channel Expansion (`arXiv:2612.11662`)

- **Paper:** Weikang Li, Qi Ye, Dong-Ling Deng, *Absence and Presence of Noise-Robust Quantum Learning Advantage*, [`arXiv:2612.11662`](https://arxiv.org/abs/2612.11662) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_quantum_learning_depolarizing_bound.py`](./verify_quantum_learning_depolarizing_bound.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/QuantumLearningDepolarizingBound.lean`](./lean/QuantumLearningDepolarizingBound.lean)

## Verified Core Results
1. **Multiqubit Depolarizing Expansion & Trace Normalization (`eq:main-replace`, `si:eq-depol`):** For $n$-qubit tensor depolarizing channel $\mathcal{D}_p^{\otimes n}(\rho) = \sum_{S\subseteq [n]} (1-p)^{|S|} p^{n-|S|} \rho_S \otimes \frac{I_{S^c}}{2^{n-|S|}}$, binomial probability weights sum identically to $((1-p)+p)^n = 1$, preserving trace $\operatorname{Tr}(\mathcal{D}_p^{\otimes n}(\rho)) = 1$ and purity contraction on single-qubit states $\mathcal{D}_p(X) = (1-p)X + p\operatorname{Tr}(X)I/2$.
2. **Stabilizer Weight Potential & Global Trace-Distance Envelope (`eq:main-nu`, `eq:main-logwidth`, `si:lem-global`):** Computes exact rational weight series $\nu(H) = \sum_{0\ne h\in H} (2/3)^{\mathrm{wt}(h)}$ for binary linear stabilizer codes, global tomography trace distance $\|\hat\sigma - \sigma\|_1 \le n a + 2 b_G(K, q)$, and depth decay $m(1 - p^{W+1})^{L_y}$.
