# Cartan Subalgebras of the Toeplitz Algebra: Constructive Lean 4 Universal Unilateral Shift Isometry S*S = I & Rank-1 Defect I - SS* = P_0, Cartan Normalizer Shift & Fredholm Index Additivity + Zero-Axiom [] Commutativity Kernel

- **Original Paper:** Grigoris Kopsacheilis, Philipp Sibbel, [arXiv:2612.03999](https://arxiv.org/abs/2612.03999)
- **Date (UTC):** 2026-12-03T11:43:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec01dcea7a541e9f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_toeplitz_cartan_subalgebras.py`](src/verify_toeplitz_cartan_subalgebras.py), [`lean/ToeplitzCartanSubalgebras.lean`](lean/ToeplitzCartanSubalgebras.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Grigoris Kopsacheilis and Philipp Sibbel ([arXiv:2612.03999](https://arxiv.org/abs/2612.03999), *Cartan subalgebras of the Toeplitz algebra*) classify Cartan subalgebras inside the Toeplitz algebra and non-trivial `C(S^1)`-by-compact extensions.

## Our Verified Contribution

1. **Universal Unilateral Shift Isometry `S^* S = I` & Rank-1 Compact Defect `I - S S^* = P_0`, Universal Diagonal Cartan Normalizer Action `S^* D S` & Fredholm Index Additivity `ind(S^(k1+k2)) = -(k1+k2)` + Zero-Axiom `[]` Diagonal Commutativity & Commutator-Trace Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the defining non-trivial extension relations of the Toeplitz algebra.
2. **`N = 8` Truncated Toeplitz Shift `S^* S`, `I - S S^* = P_0`, Cartan Normalizer Conjugation `S^* diag(d) S` & Winding Index Audit (Python `0/0/0`):** certifies exact operator-algebraic matrix identities.
