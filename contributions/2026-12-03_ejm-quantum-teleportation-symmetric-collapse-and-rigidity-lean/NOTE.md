# Probabilistic Quantum Teleportation via Elegant Joint Measurement (EJM): Constructive Lean 4 Exact Symmetric Collapse P_succ = 2*min(b^2, d^2), Unitarity Rigidity & Basis Orthonormality

- **Original Paper:** Wen-Jing Wei, Feng-Li Yan & Ting Gao, [arXiv:2612.03022](https://arxiv.org/abs/2612.03022)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0764e10ac1fb903c`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_ejm_teleportation_success.py`](src/verify_ejm_teleportation_success.py), [`lean/EJMTeleportationSuccess.lean`](lean/EJMTeleportationSuccess.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wen-Jing Wei, Feng-Li Yan, and Ting Gao ([arXiv:2612.03022](https://arxiv.org/abs/2612.03022), *The success probability of quantum teleportation based on the elegant joint measurement*) derive the analytical success probability for probabilistic quantum teleportation using a general bipartite channel and the `theta`-parameterized elegant joint measurement (EJM) basis, showing exact symmetry between channel and measurement entanglement.

## Our Verified Contribution

1. **Exact Symmetric Collapse `P_succ = 2*min(b^2, d^2)`, Unitarity Rigidity & Orthonormal EJM Basis (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for ALL normalized squared Schmidt weights `(a2, b2)` (`a2 + b2 = S, b2 <= a2`) and `(c2, d2)` (`c2 + d2 = S, d2 <= c2`, `S > 0`): (a) **exact algebraic collapse & channel-measurement symmetry**: `2*b2*d2 + 2*min(a2*d2, b2*c2) = 2*S*min(b2, d2) = 2*d2*b2 + 2*min(c2*b2, d2*a2)`; (b) exact unitarity ceiling `2*min(b2, d2) <= S`, **deterministic-teleportation rigidity** `2*min(b2, d2) = S <-> (a2 = b2 /\ c2 = d2)` (unit success probability iff BOTH channel and measurement are maximally entangled!), and BSM limit `c2 = d2 -> P_succ = 2*b2`; and (c) exact Gram `= R^2 * I_4` orthonormality of the 4-state `theta`-parameterized generalized Bell/EJM basis.
2. **169-Pair Rational Teleportation Collapse & Pythagorean Basis Audit (Python `0/0/0`):** Verifies exact symmetric collapse across `169` rational channel-measurement pairs, `13` BSM-limit cases, unique unit-probability point, and `4` Pythagorean orthonormal EJM bases.
