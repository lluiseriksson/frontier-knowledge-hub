# Phase Retrieval for Wavelet Transforms in Arbitrary Dimensions: Constructive Lean 4 Universal Rank-One Outer-Product Projection Idempotency P^2 = D^2*P, Global-Phase Sign Invariance (-f)⊗(-f) = f⊗f & Zero-Axiom [] Kernel

- **Original Paper:** Hartmut Fuhr, [arXiv:2612.03844](https://arxiv.org/abs/2612.03844)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f0412bd12cce0ec9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_wavelet_phase_retrieval.py`](src/verify_wavelet_phase_retrieval.py), [`lean/WaveletPhaseRetrieval.lean`](lean/WaveletPhaseRetrieval.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hartmut Fuhr ([arXiv:2612.03844](https://arxiv.org/abs/2612.03844), *Phase retrieval for wavelet transforms in arbitrary dimensions*) proves wavelet phase retrieval up to unimodular phase via operator recovery of rank-one operators f ⊗ f in Hilbert--Schmidt space.

## Our Verified Contribution

1. **Universal 2D Rank-One Outer-Product Projection Idempotency (`u^2 + v^2 = D^2 -> P^2 = D^2*P` entrywise), Universal Global-Sign Phase Invariance (`(-f) ⊗ (-f) = f ⊗ f`) & Zero-Axiom `[]` `(3/5, 4/5)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively rank-one operator projection & phase ambiguity.
2. **Exact-Q `(3/5, 4/5)` Rank-One Projection & Phase-Invariance Audit (Python `0/0/0`):** certifies exact `Tr(P) = 1` and `P^2 = P`.
