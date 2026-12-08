# Cycle #2019 — Coherent Covariance-Scaled Quantum Random Walks & Pair-Difference Identity (`arXiv:2612.11699`)

- **Paper:** Amelia Fargason, Rasmit Devkota, *Coherent covariance-scaled quantum random walks on an adaptive mesh*, [`arXiv:2612.11699`](https://arxiv.org/abs/2612.11699) (`quant-ph`, `astro-ph.IM`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_coherent_covariance_quantum_walk.py`](./verify_coherent_covariance_quantum_walk.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/CoherentCovarianceQuantumWalk.lean`](./lean/CoherentCovarianceQuantumWalk.lean)

## Verified Core Results
1. **Sample-Covariance Pair-Difference Identity (`eq:sample_Sigma`, `eq:pair-difference-identity`):** Exact rational verification that $\widehat{\Sigma}_N = \frac{1}{N-1}\sum_{i=1}^N (\xi^{(i)} - \widehat{\mu}_N)(\xi^{(i)} - \widehat{\mu}_N)^\top = \frac{1}{N(N-1)}\sum_{1\le a < b\le N}(\xi^{(a)} - \xi^{(b)})(\xi^{(a)} - \xi^{(b)})^\top$ across multidimensional parameter histories.
2. **Pair-Sum & Single-Pair Quantum Walk Covariance Recovery (`eq:random_signs`, `eq:pair-sum-covariance`, `eq:single-pair-step`):** Verifies zero-mean ternary coin $R_{ab} \in \{-1,0,+1\}$ with $\mathbb{P}[R_{ab}=\pm 1] = q/2$, $q = \gamma^2/(N(N-1))$, matching $\operatorname{Cov}(\Delta \mid X_N) = \nu I_d + \gamma^2 \widehat{\Sigma}_N$, plus isotropic single-pair $\widetilde{\xi} = (\gamma/\sqrt{2})\xi$ and coin-telescoping $\xi^{(b)} - \xi^{(a)} = \sum_{t=a+1}^b \sum_\ell c_{t,\ell} v_\ell$.
