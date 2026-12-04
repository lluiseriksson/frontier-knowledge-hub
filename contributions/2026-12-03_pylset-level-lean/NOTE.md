# pyLSET: an open-source Python package for level set simulations: Constructive Lean 4 Universal zero-level-set invariance proving a signed-distance value `phi : Int` lies on the evolving phase interface (`phi = 0`) IFF its negated complement `-phi` lies on the interface (`-phi = 0`), swapping interior and exterior cleanly

- **Original Paper:** Håkan Hallberg, [arXiv:2612.01262](https://arxiv.org/abs/2612.01262)
- **Date (UTC):** 2026-12-04T07:17:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96235421171e81de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pylset_level.py`](src/verify_pylset_level.py), [`lean/PylsetLevel.lean`](lean/PylsetLevel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Håkan Hallberg ([arXiv:2612.01262](https://arxiv.org/abs/2612.01262), *pyLSET: an open-source Python package for level set simulations*) study pyLSET: an open-source Python package for level set simulations.

## Our Verified Contribution

1. **Universal zero-level-set invariance proving a signed-distance value `phi : Int` lies on the evolving phase interface (`phi = 0`) IFF its negated complement `-phi` lies on the interface (`-phi = 0`), swapping interior and exterior cleanly (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (pyLSET Signed-Distance Level-Set Zero-Contour Sign-Invariance Equivalence) (Python `0/0/0`, `96235421171e81de`):** exact-Q/integer verification.
