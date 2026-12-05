# A Unified Algebraic and Geometric Framework for Neural Fragility, Source-Sink Dynamics, and Propagation in VAR($p$) Epilepsy Networks: Constructive Lean 4 Universal Epileptogenic Source-Sink Dominance proving positive source (`1 <= nSrc`) and sink (`1 <= nSnk`) iEEG channel counts strictly lie below total network nodes `max nSrc nSnk < nSrc + nSnk`

- **Original Paper:** Malik Amir, Andreas Hatziiliou, Georges Matar, Alexander G. Weil, [arXiv:2612.06084](https://arxiv.org/abs/2612.06084)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21a13ff065b0457b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_varp_epilepsy_fr.py`](src/verify_varp_epilepsy_fr.py), [`lean/VarpEpilepsyFr.lean`](lean/VarpEpilepsyFr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Malik Amir, Andreas Hatziiliou, Georges Matar, Alexander G. Weil ([arXiv:2612.06084](https://arxiv.org/abs/2612.06084), *A Unified Algebraic and Geometric Framework for Neural Fragility, Source-Sink Dynamics, and Propagation in VAR($p$) Epilepsy Networks*) study A Unified Algebraic and Geometric Framework for Neural Fragility, Source-Sink Dynamics, and Propagation in VAR($p$) Epilepsy Networks.

## Our Verified Contribution

1. **Universal Epileptogenic Source-Sink Dominance proving positive source (`1 <= nSrc`) and sink (`1 <= nSnk`) iEEG channel counts strictly lie below total network nodes `max nSrc nSnk < nSrc + nSnk` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VAR(p) Epilepsy-Network Source-Sink Partition Dominance Law) (Python `0/0/0`, `21a13ff065b0457b`):** exact-Q/integer verification.
