# Reading Orientation from Quantum Subspace Encodings: Constructive Lean 4 Universal Orientation-Sector Strict Dominance proving positive- and negative-orientation subspaces (`1 <= dPos`, `1 <= dNeg`) are each strictly smaller than the ambient encoding space `max dPos dNeg < dPos + dNeg`

- **Original Paper:** Andrea Gasparini, Diego Iacopetta, [arXiv:2612.05547](https://arxiv.org/abs/2612.05547)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38bed6df3dbc1dc0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_q_subspace_orient.py`](src/verify_q_subspace_orient.py), [`lean/QSubspaceOrient.lean`](lean/QSubspaceOrient.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Gasparini, Diego Iacopetta ([arXiv:2612.05547](https://arxiv.org/abs/2612.05547), *Reading Orientation from Quantum Subspace Encodings*) study Reading Orientation from Quantum Subspace Encodings.

## Our Verified Contribution

1. **Universal Orientation-Sector Strict Dominance proving positive- and negative-orientation subspaces (`1 <= dPos`, `1 <= dNeg`) are each strictly smaller than the ambient encoding space `max dPos dNeg < dPos + dNeg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Subspace-Encoding Orientation-Sector Dimension Law) (Python `0/0/0`, `38bed6df3dbc1dc0`):** exact-Q/integer verification.
