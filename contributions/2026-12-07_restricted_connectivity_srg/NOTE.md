# Cycle #1341 — The Restricted Connectivity of Strongly Regular Graphs

- **Source:** [arXiv:2612.07164](https://arxiv.org/abs/2612.07164) (`math.CO`)
- **Authors:** Wenqian Zhang, Guang Li
- **Scope:** Zero-float exact integer verification of strongly regular graph feasibility ($k(k-\lambda-1) = \mu(v-k-1)$), exact restricted connectivity $\kappa_2(G)$ vs. $\xi = 2k-\lambda-2$ across Petersen, Rook $L_2(3)$, Paley $P(13)$, Triangular $T(6)$, and Clebsch graphs, Brouwer–Haemers/CKK separator inequality, Lemma `lem:mom` union-neighborhood inequality, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_restricted_connectivity_srg.py`](verify_restricted_connectivity_srg.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`RestrictedConnectivitySrg.lean`](lean/RestrictedConnectivitySrg.lean)
