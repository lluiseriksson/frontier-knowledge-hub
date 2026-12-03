# Sattva: A Hardware-Algorithm Co-Designed SAT Solving Accelerator with Off-Chip Scalability: Constructive Lean 4 Zero-axiom `[]` exhaustive 2-literal CDCL unit-propagation & conflict-detection theorem

- **Original Paper:** Huifeng Ke, Michael Lo, Justin Oh, Sihao Liu, Tony Nowatzki, Jason Cong, [arXiv:2612.02939](https://arxiv.org/abs/2612.02939)
- **Date (UTC):** 2026-12-03T22:41:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f927c30b4944ef1e`), Lean 4.36.0 `2/2` (**ALL `2/2` axiom-free `[]`**)
- **Files:** [`src/verify_sattva_sat_unit.py`](src/verify_sattva_sat_unit.py), [`lean/SattvaSatUnit.lean`](lean/SattvaSatUnit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huifeng Ke, Michael Lo, Justin Oh, Sihao Liu, Tony Nowatzki, Jason Cong ([arXiv:2612.02939](https://arxiv.org/abs/2612.02939), *Sattva: A Hardware-Algorithm Co-Designed SAT Solving Accelerator with Off-Chip Scalability*) study Sattva: A Hardware-Algorithm Co-Designed SAT Solving Accelerator with Off-Chip Scalability.

## Our Verified Contribution

1. **Zero-axiom `[]` exhaustive 2-literal CDCL unit-propagation & conflict-detection theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`Sattva` Hardware CDCL SAT Accelerator: Unit-Clause Propagation Soundness) (Python `0/0/0`, `f927c30b4944ef1e`):** exact-Q/integer verification.
