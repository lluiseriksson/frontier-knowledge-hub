# arXiv:2612.09114 — Concolic End-to-End Error Budgeting for Fault-Tolerant Quantum Hamiltonian Simulation

- **Authors:** Zirui Li, Chenxuan Li, Eddy Zhang, Costin Iancu
- **arXiv:** `2612.09114`
- **Contribution ID:** `2026-12-08_concolic_quantum_error_budgeting`

## Formalized Results
Exact zero-float rational/complex-rational verification over $\mathbb Q[i]$ and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact half-diamond distance vs spectral distance Lemma (`lem:spectral-diamond`): for exact rational unitaries $V, W \in U(2)$ over $\mathbb Q[i]$, verifying the density-matrix decomposition $V\rho V^\dagger - W\rho W^\dagger = \Delta \rho V^\dagger + e^{i\phi} W \rho \Delta^\dagger$ and exact half-normalization compatibility $d_\diamond(\mathcal V, \mathcal W) \le \delta(V, W)$.
2. Exact telescoping unitary-product & CPTP-channel composition (`lem:unitary-products`, `lem:channel-compositions`): $\delta(V_m \cdots V_1, W_m \cdots W_1) \le \sum_{i=1}^m \delta(V_i, W_i)$ via exact phase accumulation $\phi = \sum \phi_i$.
3. Stochastic Pauli fault attainment & union-bound tightness (`lem:failure-probability`): verifying equal-superposition orthogonalization $\langle \psi | P | \psi \rangle = 0 \implies d_\diamond(\Phi, \Psi) = p$, plus exact remainder sandwich $0 \le \sum p_i - (1 - \prod (1 - p_i)) \le (\sum p_i)^2$ (`appendix_lemmas.tex`).
4. Concolic block synthesis subadditivity (`eq:total-budget`, `eq:block-sum`, `eq:logical-sum`): $\epsilon_{\mathrm{stat}} + \epsilon_{\mathrm{trot}} + 2\|O\|(\epsilon_{\mathrm{syn}} + \epsilon_{\mathrm{magic}}) \le \epsilon_{\mathrm{acc}}$ and strict unitary cancellation savings $r\sum_j e_j \le r \sum_i \epsilon_i$.
