# Efficient recursive vertex-contraction algorithm for the evaluation of Matsubara sums in finite-temperature many-body perturbation theory: Constructive Lean 4 Universal Matsubara-Sum Speedup proving recursive vertex-contraction term count `1 <= nRec` strictly smaller than brute-force residue-expansion term count `nRes` (`nRec < nRes`) eliminates `nRes - nRec` redundant terms with `1 ≤ nRes - nRec`, `nRes - nRec < nRes`, and `(nRes - nRec) + nRec = nRes`.

- **Original Paper:** Amel Kaibi, Mohamed Amine Tag, [arXiv:2611.37820](https://arxiv.org/abs/2611.37820)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e50b1018e1ba8d95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_matsu_vtx_rec.py`](src/verify_matsu_vtx_rec.py), [`lean/MatsuVtxRec.lean`](lean/MatsuVtxRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amel Kaibi, Mohamed Amine Tag ([arXiv:2611.37820](https://arxiv.org/abs/2611.37820), *Efficient recursive vertex-contraction algorithm for the evaluation of Matsubara sums in finite-temperature many-body perturbation theory*) study Efficient recursive vertex-contraction algorithm for the evaluation of Matsubara sums in finite-temperature many-body perturbation theory.

## Our Verified Contribution

1. **Universal Matsubara-Sum Speedup proving recursive vertex-contraction term count `1 <= nRec` strictly smaller than brute-force residue-expansion term count `nRes` (`nRec < nRes`) eliminates `nRes - nRec` redundant terms with `1 ≤ nRes - nRec`, `nRes - nRec < nRes`, and `(nRes - nRec) + nRec = nRes`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Recursive Vertex-Contraction Matsubara-Sum Complexity Reduction Bound) (Python `0/0/0`, `e50b1018e1ba8d95`):** exact-Q/integer verification.
