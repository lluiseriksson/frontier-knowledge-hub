# SemanticStress: A Dose-Controlled Benchmark for Visual-Semantic Grounding: Constructive Lean 4 Universal dose-response ladder proving ordered semantic-stress doses (`d1 < d2` and `d2 < d3`) decompose total stress span additively (`d3 - d1 = (d3 - d2) + (d2 - d1)`)

- **Original Paper:** Haoran Zhao, Biao Xiang, Sehyuk Park, Eduard Hovy, Caren Han, [arXiv:2612.01508](https://arxiv.org/abs/2612.01508)
- **Date (UTC):** 2026-12-04T09:45:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a26a4967f1a96df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_semstress_dose_mono.py`](src/verify_semstress_dose_mono.py), [`lean/SemstressDoseMono.lean`](lean/SemstressDoseMono.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoran Zhao, Biao Xiang, Sehyuk Park, Eduard Hovy, Caren Han ([arXiv:2612.01508](https://arxiv.org/abs/2612.01508), *SemanticStress: A Dose-Controlled Benchmark for Visual-Semantic Grounding*) study SemanticStress: A Dose-Controlled Benchmark for Visual-Semantic Grounding.

## Our Verified Contribution

1. **Universal dose-response ladder proving ordered semantic-stress doses (`d1 < d2` and `d2 < d3`) decompose total stress span additively (`d3 - d1 = (d3 - d2) + (d2 - d1)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SemanticStress Dose-Controlled Grounding Span Additivity) (Python `0/0/0`, `6a26a4967f1a96df`):** exact-Q/integer verification.
