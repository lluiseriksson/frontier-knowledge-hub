# Cycle #2147 — Neural Fock Flow Löwdin Idempotence & Commutator Tangency (`arXiv:2612.11410`)

- **Paper:** Yuxuan Zeng, Xiaodong Cao, Taoyuze Lv, Zhicheng Zhong, *Navigating the Kohn-Sham Energy Landscape with Neural Fock Flow*, [`arXiv:2612.11410`](https://arxiv.org/abs/2612.11410) (`cond-mat.mtrl-sci`, `physics.comp-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_neural_fock_lowdin_idempotence.py`](./verify_neural_fock_lowdin_idempotence.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/NeuralFockLowdinIdempotence.lean`](./lean/NeuralFockLowdinIdempotence.lean)

## Verified Core Results
1. **Similarity-Transformed Density Matrix Idempotence (`eq:lowdin`):** Exact matrix verification over $\mathbb{Q}^{2\times 2}$ and $\mathbb{Q}^{3\times 3}$ confirming $\mathbf{P}_0^2 = \mathbf{P}_0 \implies (M \mathbf{P}_0 M^{-1})^2 = M \mathbf{P}_0 M^{-1}$ and trace invariance $\operatorname{tr}(P) = \operatorname{tr}(P_0) = N_{\text{occ}}$.
2. **Idempotent Tangent Commutator Identities (`eq:flow-gen`):** Exact check that for $\delta \tilde{\mathbf{X}} = [\mathbf{P}, \tilde{\mathbf{F}}]$, $\operatorname{tr}(\mathbf{P} \delta \tilde{\mathbf{X}}) = 0$ and $[\mathbf{P}, \delta \tilde{\mathbf{X}}] = \mathbf{P} \tilde{\mathbf{F}} (I - \mathbf{P}) + (I - \mathbf{P}) \tilde{\mathbf{F}} \mathbf{P}$ cleanly in $\mathbb{Q}$.
