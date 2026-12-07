# Cycle #1374 — Tensor Decomposition Beyond the Spectral Threshold

- **Source:** [arXiv:2612.07768](https://arxiv.org/abs/2612.07768) (`cs.DS`)
- **Authors:** Agastya Vibhuti Jha, Davide Mazzali, Jeff Xu
- **Scope:** Exact integer and `fractions.Fraction` verification of Theorem `thm:tensor-decomposition-tradeoff` Sum-of-Squares rank regimes $m \sim n^{k/2}\ell^{k/2-1}$ ($k=3,4$), exact Sylvester–Hadamard recovery at $n \in \{4,8,16\}$, and an explicit overcomplete $5$-coset quadratic-bent signed tensor of rank $m = 80 > 16^{3/2} = 64$ on $\{\pm 1\}^{16}$ with bounded pairwise correlation $|\langle v_i, v_j \rangle| = 4$ and $4$th-order signal dominance, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction` / integer): [`verify_tensor_decomposition_spectral_threshold.py`](verify_tensor_decomposition_spectral_threshold.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`TensorDecompositionSpectralThreshold.lean`](lean/TensorDecompositionSpectralThreshold.lean)
