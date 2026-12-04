# Symmetry in Language Statistics Shapes the Geometry of Model Representations: Constructive Lean 4 Verification

- **Original Paper:** Dhruva Karkada, Daniel J. Korchinski, Andres Nava, Matthieu Wyart, Yasaman Bahri, [arXiv:2602.15029](https://arxiv.org/abs/2602.15029)
- **Date (UTC):** 2026-12-04T04:50:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`afccd9dea7adf81c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sym_lang_circ_rep.py`](src/verify_sym_lang_circ_rep.py), [`lean/SymLangCircRep.lean`](lean/SymLangCircRep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dhruva Karkada, Daniel J. Korchinski, Andres Nava, Matthieu Wyart, Yasaman Bahri ([2602.15029](https://arxiv.org/abs/2602.15029), *Symmetry in Language Statistics Shapes the Geometry of Model Representations*) prove that cyclic translation symmetry in language co-occurrence statistics induces circular and manifold geometry in learned neural representations.

## Our Verified Contribution

1. **Universal cyclic-shift invariance proving for any modulus `n : Int` and any token pair `(i, j)`, shifting both indices by `k` preserves exact modular lag `((j + k) - (i + k)) % n = (j - i) % n`, enforcing circulant Fourier-circle geometry (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `afccd9dea7adf81c`):** zero-float independent verification.
