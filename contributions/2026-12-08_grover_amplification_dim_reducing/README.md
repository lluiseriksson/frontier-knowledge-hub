# State Preparation by Grover-Type Amplification in Dimension-Reducing Hilbert Spaces (`arXiv:2612.11332`)

- **Cycle:** `#1850` | **Contrib:** `#18361` | **Domain:** `quant-ph` (Quantum Information & Quantum Algorithms)
- **Paper:** *State preparation by Grover-type amplification in dimension-reducing Hilbert spaces*, `arXiv:2612.11332`
- **Python Verifier:** [`verify_grover_amplification_dim_reducing.py`](./verify_grover_amplification_dim_reducing.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/GroverAmplificationDimReducing.lean`](./lean/GroverAmplificationDimReducing.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Suffix Subspace Circuit Budgets (`Lem. range`, `Lem. suffix`):** Preparing the uniform range state $V_M|0^n\rangle = M^{-1/2}\sum_{j=0}^{M-1}|j\rangle$ ($1 \le M \le N$) and suffix generator $A_k = X^{\otimes n} V_{N-k}$ requires at most $n-1$ $R_y$ rotations, $n$ controlled-$H^{\otimes p}$ blocks (at most $n-1$ qubit controls), $n(n-1)/2$ total Hadamards, and $n$ Pauli-$X$ gates.
2. **Grover Rotation Angle Progression (`Prop. geometry`):** Standard reflections satisfy $Q_k(\pi,\pi)|\psi(a)\rangle = -|\psi(a + 2\theta_k)\rangle$, linearly advancing the angle $a_m = (2m+1)\theta_k$ with overlap bound $|\langle k|\cdot\rangle| \le (2m+1)\sin\theta_k$ via discrete triangle inequality on complex unit rotations.
3. **Exact Amplitude Phase-Tuning Feasibility (`Prop. tuning`, `Cor. feasible`):** Sweeping arbitrary phases $(\phi, \varphi) \in \mathbb{R}^2$ covers the closed amplitude interval $[L, U]$ with $L = \sin a_{m-1}$ ($m \ge 1$, $0$ at $m=0$) and $U = \sin(a_m + 2\theta_k)$, guaranteeing exact target tuning $|\langle k|\cdot\rangle| = \tau_k$.
