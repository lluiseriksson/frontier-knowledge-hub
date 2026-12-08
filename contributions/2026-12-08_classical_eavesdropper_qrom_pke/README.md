# Classical Eavesdroppers Break Public-Key Encryption from Quantum Random Oracles (`arXiv:2612.11454`)

Pure-stdlib exact rational probability verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of classical eavesdropper attacks on quantum random oracle PKE schemes and polynomial query decompositions (arXiv:2612.11454):

- Exact $\mathbb{Q}$ verification of query-complexity bounds in $w(T_2 + T_3)$, $\min(wT, \ell)$, decision-tree simulation error $|\mathbb{E}[f(h)] - \mathbb{E}[g(h)]| \le z$, and explicit quantum-ciphertext PKE models $\rho_b = D_1 W D_0 W |b 0^{m-1}\rangle$.

## Files
- `verify_classical_eavesdropper_qrom_pke.py` — pure-stdlib zero-float QROM attack & simulation verifier.
- `lean/ClassicalEavesdropperQromPke.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
