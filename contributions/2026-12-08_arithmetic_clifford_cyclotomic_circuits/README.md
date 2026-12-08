# An Arithmetic Characterization of Clifford-Cyclotomic Circuits (`arXiv:2612.11384`)

Pure-stdlib exact cyclotomic-matrix verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of ancilla-free Clifford+$T_{p,k}$ determinant groups $\Delta_{p,k,n}$ and arithmetic unitary synthesis (arXiv:2612.11384):

- Exact $\mathbb{Z}[\zeta_{p^k}]$ verification of determinant groups $\mu_{2^{\max(k+1-n,0)}}$ ($p=2$) and $\{\pm 1\}\mu_{p^{\max(k-n,0)}}$ ($p$ odd), norm-1 phase roots $\mu_{2p}$, and involutive flat reflections $r_v = I - v v^\dagger / p$.

## Files
- `verify_arithmetic_clifford_cyclotomic_circuits.py` — pure-stdlib exact cyclotomic unitary verifier.
- `lean/ArithmeticCliffordCyclotomicCircuits.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
