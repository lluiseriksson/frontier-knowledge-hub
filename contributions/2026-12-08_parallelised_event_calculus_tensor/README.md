# Cycle #2150 — Parallelised Event Calculus Affine Composition (`arXiv:2612.11401`)

- **Paper:** Periklis Mantenoglou, Efthimis Tsilionis, Alexander Artikis, Pedro Zuidberg Dos Martires, *Parallelised Inference in the Event Calculus*, [`arXiv:2612.11401`](https://arxiv.org/abs/2612.11401) (`cs.AI`, `cs.DC`, `cs.LO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_parallelised_event_calculus_tensor.py`](./verify_parallelised_event_calculus_tensor.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ParallelisedEventCalculusTensor.lean`](./lean/ParallelisedEventCalculusTensor.lean)

## Verified Core Results
1. **Affine Probabilistic Event-Calculus Operator (`eq:h_prob_simple`, `eq:affine_prob`, `eq:pholds_comp`):** Exact checks on $p_{\text{holds}}[T] = (p_{\neg\text{term}}[T-1] - p_{\text{init}\land\neg\text{term}}[T-1])\, p_{\text{holds}}[T-1] + p_{\text{init}}[T-1]$ and associative composition of affine prefix maps $\tilde{R}_T \circ \dots \circ \tilde{R}_1$.
2. **Boolean Tensor-EC Equivalence (`eq:ec_recurrence`, `eq:affine_boolean`):** Exact discrete Boolean scan verification matching sequential step-by-step evaluation across arbitrary event windows.
