# Automating Induction-Reduction for Concurrent Object Proofs: Constructive Lean 4 Universal Lipton Right-Mover k-Step Trace Commutation (R; A^k <= A^k; R) & Deterministic Iterated Commutation

- **Original Paper:** Mihai Nicola, Constantin Enea, Eric Koskinen, [arXiv:2612.00280](https://arxiv.org/abs/2612.00280)
- **Date (UTC):** 2026-12-03T17:02:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7db777b1206a6a9`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_lipton_ind_red.py`](src/verify_lipton_ind_red.py), [`lean/LiptonIndRed.lean`](lean/LiptonIndRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mihai Nicola, Constantin Enea, Eric Koskinen ([arXiv:2612.00280](https://arxiv.org/abs/2612.00280), *Automating Induction-Reduction for Concurrent Object Proofs*) integrate trace induction with unbounded Lipton left/right reductions into automatically verifiable IRSpecs for concurrent objects.

## Our Verified Contribution

1. **Universal Lipton Right-Mover k-Step Trace Commutation (R; A^k <= A^k; R) & Deterministic Iterated Commutation (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact k=0..11 Disjoint-Thread Trace Commutation Audit (Python `0/0/0`, `e7db777b1206a6a9`):** exact-Q/integer verification.
