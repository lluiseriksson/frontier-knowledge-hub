# Delta-Encoded Ising Engine for MIMO Detection: Constructive Lean 4 Proofs of eq:copy, Prop 1 Flip Margin, Exact Energy Delta & 64-State Orbit Audit

- **Original Paper:** Seungki Hong & Taekwang Jang, [arXiv:2612.01452](https://arxiv.org/abs/2612.01452)
- **Date (UTC):** 2026-12-02T23:17:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47c7aa033a287a90`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_delta_ising_mimo.py`](src/verify_delta_ising_mimo.py), [`lean/DeltaIsingMIMO.lean`](lean/DeltaIsingMIMO.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seungki Hong and Taekwang Jang ([arXiv:2612.01452](https://arxiv.org/abs/2612.01452), *Test in Parallel, Flip in Sequence: A Delta-Encoded Ising Engine for MIMO Detection*) derive the Ising energy (`eq:ising`), shared-field copy identity `s_{c,m} u_{c,m} = s_{c,m} v_m + 2 G_{mm}` (`eq:copy`), Proposition 1 (synchronous flip guarantee under `sigma * v_m < -(2 G_{mm} + q + 2 T)` and `T = 0` period `<= 2`), and hardware cycle formulas `C_Ch = L + F`, `C_SA = SN + F_SA`, `C_PT = tau(1+ell)` (`eq:cycles`).

## Our Verified Contribution

1. **Constructive Proofs of `eq:copy`, Proposition 1 & Exact Delta-Update (Lean 4):** Proves `s * (v + 2*G*s) = s*v + 2*G` for all `s^2 = 1`, proves the Proposition 1 synchronous flip test `sigma * u + q < r` unconditionally for all noise `r >= -2*T`, proves the exact single-spin energy delta `2 * s_k * (h_k + 2*c_k)` and incremental field update `-4 * J_{jk} * s_k`, and certifies `eq:cycles` for `N = 64` with zero axioms.
2. **200-Flip Trajectory, Multi-Copy MIMO & 64-State Period-<=2 Audit (Python `0/0/0`):** Verifies bit-exact delta-encoded field updates across `200` flips (`N = 8`), verifies `eq:copy` across `12` MIMO spin copies (`M = 3, P = 4`), and exhaustively verifies Proposition 1's `T = 0` period `<= 2` property across all `2^6 = 64` initial states.
