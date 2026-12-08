# Cycle #2013 — de Sitter Virasoro Crossed-Star & CRT Involution Algebra (`arXiv:2612.11700`)

- **Paper:** Chethan Krishnan, *de Sitter Quantum Gravity from Observer Bootstrap*, [`arXiv:2612.11700`](https://arxiv.org/abs/2612.11700) (`hep-th`).
- **Verification scripts:**
  - Zero-float exact Virasoro/complex-central-charge verifier: [`verify_desitter_virasoro_crt_involution.py`](./verify_desitter_virasoro_crt_involution.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/DesitterVirasoroCrtInvolution.lean`](./lean/DesitterVirasoroCrtInvolution.lean)

## Verified Core Results
1. **Crossed-Star & CRT Involution Commutativity (`lem:unique-star`, `lem:theta`, `eq:star-theta-r`):** On complexified Virasoro sum $\mathrm{Vir}_c \oplus \mathrm{Vir}_{c^*}$, mode reflection $r(L_n^\pm) = L_{-n}^\pm$ and antilinear CRT swap $\Theta L_n^\pm \Theta^{-1} = L_n^\mp$ commute ($\dagger = \Theta \circ r = r \circ \Theta$) and square to the identity, turning $M_n = L_n^+ + L_n^-$ and $K_n = \mathrm{i}(L_n^+ - L_n^-)$ into $\Theta$-invariant Hermitian operators $M_n^\dagger = M_{-n}$, $K_n^\dagger = K_{-n}$.
2. **Real-Basis Virasoro Brackets & Central Anomaly Check (`eq:MK-def`):** $[M_n, M_m] = (n-m)M_{n+m} + 26\,a_n\delta_{n+m,0}$ and $[K_n, K_m] = -(n-m)M_{n+m} - 26\,a_n\delta_{n+m,0}$, with exact Jacobi / central anomaly $c_+ + c_- = 26$ ($\operatorname{Re} c = 13$) cancellation across mode gradings.
