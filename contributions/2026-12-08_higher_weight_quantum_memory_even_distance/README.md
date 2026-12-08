# Cycle #2028 — Higher-Weight Generalized Bivariate Codes: Commutativity & Even Distance (`arXiv:2612.11714`)

- **Paper:** Zijian Liang, Guangqi Zhao, Yiqiu Han, Xiaotong Ni, Yu-An Chen, *Low-overhead quantum memories with higher-weight stabilizers*, [`arXiv:2612.11714`](https://arxiv.org/abs/2612.11714) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact $\mathbb{F}_2$ algebraic verifier: [`verify_higher_weight_quantum_memory_even_distance.py`](./verify_higher_weight_quantum_memory_even_distance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/HigherWeightQuantumMemoryEvenDistance.lean`](./lean/HigherWeightQuantumMemoryEvenDistance.lean)

## Verified Core Results
1. **Even-Distance Parity Theorem (`thm:evendistance`):** Exact $\mathbb{F}_2$ finite-group verification over abelian cell quotients $\Gamma = \mathbb{Z}^2 / \langle (l, s), (0, m) \rangle$ that whenever reduced stabilizer supports $\mathcal{F}, \mathcal{G}$ both have odd cardinality, summing all $X$-check or $Z$-check rows yields the all-ones parity vector $\mathbf{1}$, forcing every logical operator $v \in \ker H_X$ or $\ker H_Z$ to satisfy $\mathbf{1}\cdot v \equiv 0 \pmod 2$ (even Hamming weight).
2. **Abelian Shift Matrix Commutation & CSS Orthogonality (`eq:checks`):** Exact verification that shift matrices $L[x^u y^v]$ commute pairwise ($L[a]L[b] = L[a+b] = L[b]L[a]$), guaranteeing $H_X H_Z^\top = 0 \pmod 2$ for $[A\mid B]$ / $[B^\top \mid A^\top]$ CSS parity-check constructions.
