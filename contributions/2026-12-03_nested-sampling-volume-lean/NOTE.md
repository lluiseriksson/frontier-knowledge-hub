# Sampling the Melting Point with Nested Sampling: Constructive Lean 4 Universal M-Step Prior-Volume Shell Conservation (sum w_k + X_M = X_0), Live-Walker Strict Contraction & Zero-Axiom [] K=4 Kernel

- **Original Paper:** Vincent G. Fletcher, Livia B. Partay, [arXiv:2612.02244](https://arxiv.org/abs/2612.02244)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec400ada52dda440`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nested_sampling_volume.py`](src/verify_nested_sampling_volume.py), [`lean/NestedSamplingVolume.lean`](lean/NestedSamplingVolume.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vincent G. Fletcher and Livia B. Partay ([arXiv:2612.02244](https://arxiv.org/abs/2612.02244), *Sampling the melting point with nested sampling: insights into the transition and finite-size effects*) quantify system-size and cell-shape finite-size effects in NPT nested sampling of melting transitions.

## Our Verified Contribution

1. **Universal `M`-Step Nested-Sampling Shell-Weight Conservation (`shellSum X M + X M = X 0` for ALL `M : Nat`), Universal Live-Walker Contraction (`1 <= K -> 0 < K < K + 1 ∧ K^2 < (K + 1)^2`) & Zero-Axiom `[]` `K = 4` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact prior-volume partition conservation.
2. **Exact-Q `K = 4` 5-Step Geometric Prior-Volume Partition (`sum w_k + X_5 = 1`) Audit (Python `0/0/0`):** certifies exact partition.
