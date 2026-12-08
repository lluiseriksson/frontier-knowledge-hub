# Coherent and Incoherent Deformations of Quantum Doubles and Fracton Codes (`arXiv:2612.10362`)

**Paper:** *Coherent and incoherent deformations of non-Abelian quantum doubles and fracton codes* (arXiv:2612.10362).

## Verified Mathematical Content
- Exact $\mathbb{F}_2$ rank & ground-state degeneracy formulas for the X-cube fracton code on $L$-torus (`prop:xcube-ranks`: $\dim\ker M = 3L - 2$, $\operatorname{rank} M = L^3 - 3L + 2$, $\operatorname{rank} H_Z = 2L^3 - 3L + 1$, $\log_2 \mathrm{GSD} = 6L - 3$).
- Exact rational Dobrushin contraction verification $\rho_X \le 36/41 < 1$ and $D(G)$ non-Abelian order-4 dichotomy ($\beta_c(q) = \log(1+\sqrt{q})$, all non-Abelian $|G| \ge 6 > 4$).
- `verify_quantum_double_xcube_transitions.py` (`CHECKS=12896/12896`), `lean/QuantumDoubleXcubeTransitions.lean` (20 `Init`-only theorems, `ALL_ZERO_BAD`).
