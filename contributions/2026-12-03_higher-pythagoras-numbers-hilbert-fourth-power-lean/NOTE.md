# Higher Pythagoras Numbers of Polynomial Rings & Real Affine Curves: Constructive Lean 4 Universal Hilbert 4th-Power Identity, Compact-Circle 4th-Power Law & Zero-Axiom [] Quartic Kernel

- **Original Paper:** Tomasz Kowalczyk, [arXiv:2612.03776](https://arxiv.org/abs/2612.03776)
- **Date (UTC):** 2026-12-03T09:22:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ad8edec32184275`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_higher_pythagoras_numbers_curves.py`](src/verify_higher_pythagoras_numbers_curves.py), [`lean/HigherPythagorasNumbersCurves.lean`](lean/HigherPythagorasNumbersCurves.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tomasz Kowalczyk ([arXiv:2612.03776](https://arxiv.org/abs/2612.03776), *Higher Pythagoras numbers of univariate polynomial rings and real affine curves*) proves `p_{2d}(K[x]) = infinity` for every formally real field `K` and `d >= 2`, and characterizes `p_{2d}(R[C]) < infinity` by virtual compactness of the real affine curve `C`.

## Our Verified Contribution

1. **Universal Hilbert Fourth-Power Identity `6(x^2+y^2)^2 = (x+y)^4 + (x-y)^4 + 4x^4 + 4y^4`, Universal Compact-Circle `x^4+y^4 = r^4 - 2x^2y^2` & Zero-Axiom `[]` Quartic Sum-of-Squares Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves Hilbert's fourth-power identity for all integers, proves fourth-power boundedness on `x^2+y^2=r^2`, and certifies `4(x^4+x^2+1) = (2x^2+1)^2 + 3` with zero axioms.
2. **49-Pair Hilbert 4th-Power, Quartic Obstruction & Compact-Circle `S^1` 4th/6th-Power Audit (Python `0/0/0`):** verifies exact rational parametrization bounds on `S^1` and contrasts `p_2(R[x])=2` vs `p_{2d}(K[x])=infinity`.
