# Cycle #2092 — Cell-Free MIMO Zero-Forcing Power Normalization & Orthogonal Projector (`arXiv:2612.11669`)

- **Paper:** Muhammad Iqbal, Tabinda Ashraf, Ali Hassan Sodhro et al., *Scenario-Adaptive Power Allocation for Channel-Charting-Based Secure Cell-Free MIMO*, [`arXiv:2612.11669`](https://arxiv.org/abs/2612.11669) (`eess.SP`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_cell_free_mimo_zf_projection.py`](./verify_cell_free_mimo_zf_projection.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CellFreeMimoZfProjection.lean`](./lean/CellFreeMimoZfProjection.lean)

## Verified Core Results
1. **Zero-Forcing Precoder Total Transmit Power Conservation (`main.tex`):** Exact rational checks on `W_ZF = sqrt(P) / ||H^dagger||_F * H^dagger`, proving `||W_ZF||_F^2 == P` identically across multi-user MIMO matrices.
2. **Eavesdropper Nullspace Projector Idempotence (`P_e = I - H_e^dagger H_e`):** Exact rational `3x3` verification of `P_e^T = P_e`, `P_e^2 = P_e`, `H_e P_e = 0` (exact eavesdropper interference nulling), and norm contraction `||P_e v||_2^2 <= ||v||_2^2`.
