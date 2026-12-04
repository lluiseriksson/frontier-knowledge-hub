# Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding: Constructive Lean 4 Universal relational-completeness criterion proving symmetric set error `fp + fn` vanishes IFF the VLM selects all valid spatial relations (`fn = 0`) and only valid spatial relations (`fp = 0`)

- **Original Paper:** Jiajing Zhou, Guoqing Ma, Shangpin Peng, Weinong Wang, Takashi Isobe, Jun Yu, [arXiv:2612.02015](https://arxiv.org/abs/2612.02015)
- **Date (UTC):** 2026-12-04T07:16:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bea5c5418cfe770c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cospatial_rel.py`](src/verify_cospatial_rel.py), [`lean/CospatialRel.lean`](lean/CospatialRel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiajing Zhou, Guoqing Ma, Shangpin Peng, Weinong Wang, Takashi Isobe, Jun Yu ([arXiv:2612.02015](https://arxiv.org/abs/2612.02015), *Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding*) study Do Large VLMs Understand Spatial Relations? Benchmarking Omni-relation Spatial Understanding.

## Our Verified Contribution

1. **Universal relational-completeness criterion proving symmetric set error `fp + fn` vanishes IFF the VLM selects all valid spatial relations (`fn = 0`) and only valid spatial relations (`fp = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoSpatial-Bench Omni-Relation All-and-Only Completeness Equivalence) (Python `0/0/0`, `bea5c5418cfe770c`):** exact-Q/integer verification.
