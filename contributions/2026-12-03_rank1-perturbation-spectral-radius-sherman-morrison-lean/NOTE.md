# Bounded Spectral Radii of Rank-One Perturbations & Invariant Subspaces: Constructive Lean 4 Universal 2x2 Matrix Determinant Lemma, 3x3 Trace Shift & Zero-Axiom [] 3x3 Determinant Kernel

- **Original Paper:** Janko Bracic, Roman Drnovsek, Marko Kandic, Vladimir Muller, [arXiv:2612.04103](https://arxiv.org/abs/2612.04103)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ed27c63ebe4159c0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rank1_perturbation_spectral_radius.py`](src/verify_rank1_perturbation_spectral_radius.py), [`lean/Rank1PerturbationSpectralRadius.lean`](lean/Rank1PerturbationSpectralRadius.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Janko Bracic, Roman Drnovsek, Marko Kandic, and Vladimir Muller ([arXiv:2612.04103](https://arxiv.org/abs/2612.04103), *Bounded spectral radii of rank-one perturbations and invariant subspaces*) investigate boundedness of spectral radii under rank-one perturbations and consequences for invariant subspaces.

## Our Verified Contribution

1. **Universal 2x2 Matrix Determinant Lemma `det(A + u v^T) = det(A) + v^T adj(A) u`, Universal 3x3 Trace Shift `tr(A + u v^T) = tr(A) + v^T u` & Zero-Axiom `[]` 3x3 Determinant/Trace Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact Sylvester/Matrix Determinant Lemma for arbitrary 2x2 integer matrices and rank-1 updates, plus 3x3 trace shift and numerical kernel with zero axioms.
2. **Exact 3x3 Matrix Determinant Lemma, Sherman-Morrison Exact Resolvent Inverse & Nilpotent-to-Cyclic Spectral Jump Audit (Python `0/0/0`):** verifies `(A + uv^T) * SM_inv = I_3` and `N^3 = 0` vs `(N + e_2 e_0^T)^3 = I_3`.
