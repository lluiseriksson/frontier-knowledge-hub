# Cycle #1994 — Asymptotic Clifford Circuit Depth $4n / \log_2 n$ & Basis-Cover Bounds (`arXiv:2612.11583`)

- **Paper:** Shiro Tamiya, *The worst-case depth of Clifford circuits is asymptotically $4n/\log_2 n$*, [`arXiv:2612.11583`](https://arxiv.org/abs/2612.11583) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact integer/rational verifier: [`verify_clifford_circuit_asymptotic_depth.py`](./verify_clifford_circuit_asymptotic_depth.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/CliffordCircuitAsymptoticDepth.lean`](./lean/CliffordCircuitAsymptoticDepth.lean)

## Verified Core Results
1. **Exact Clifford Group Cardinality & Gate Order (`eq:group order`):** $|\mathcal{C}_n| = 2^{n^2 + 2n} \prod_{j=1}^n (4^j - 1)$ agrees identically with the Pauli-quotient symplectic order $|P_n/\{\pm 1,\pm\mathrm{i}\}| \cdot |\mathrm{Sp}(2n,\mathbb{F}_2)| = 4^n \cdot 2^{n^2}\prod_{j=1}^n(4^j - 1)$, counting reversible stabilizer realizations at $n=1,2,3,4$.
2. **CNOT / CZ Algebraic Semantics & Stage-Scheduled Depth Bounds (`lem:cover`, `lem:schedule`, `lem:shift`):** Exact bit-vector involution $\mathrm{CNOT}_{i\to j}^2 = I$, self-inverse phase-diagonal $\mathrm{CZ}_{i,j}^2 = I$, symplectic commutator $\mathrm{CNOT}_{i\to j}\,\mathrm{CZ}_{j,k}\,\mathrm{CNOT}_{i\to j} = \mathrm{CZ}_{i,k}\,\mathrm{CZ}_{j,k}$, and basis-cover depth envelope $\sigma = \lceil (2^c - 1)/c \rceil$ with $d_{\mathrm{CNOT}}(T(B)) \le \sigma \lambda + \sigma c^2$.
