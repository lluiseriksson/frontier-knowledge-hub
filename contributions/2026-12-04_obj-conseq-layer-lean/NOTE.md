# Objects Have Consequences: Effect-Aware Image Layered Decomposition for Object Removal and Insertion: Constructive Lean 4 Universal Effect-Aware Layer Removal Identity proving that for additive integer image composition `img = bg + obj + eff` (object plus cast shadow/reflection effect), removing both `obj` and `eff` exactly recovers clean background `img - obj - eff = bg`

- **Original Paper:** Shivam Singh, Srujana Gattupalli, Samarth Gupta, YZ Yang, Vidya Narayanan, [arXiv:2612.05042](https://arxiv.org/abs/2612.05042)
- **Date (UTC):** 2026-12-04T19:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`60d596865b7425fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_obj_conseq_layer.py`](src/verify_obj_conseq_layer.py), [`lean/ObjConseqLayer.lean`](lean/ObjConseqLayer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shivam Singh, Srujana Gattupalli, Samarth Gupta, YZ Yang, Vidya Narayanan ([arXiv:2612.05042](https://arxiv.org/abs/2612.05042), *Objects Have Consequences: Effect-Aware Image Layered Decomposition for Object Removal and Insertion*) study Objects Have Consequences: Effect-Aware Image Layered Decomposition for Object Removal and Insertion.

## Our Verified Contribution

1. **Universal Effect-Aware Layer Removal Identity proving that for additive integer image composition `img = bg + obj + eff` (object plus cast shadow/reflection effect), removing both `obj` and `eff` exactly recovers clean background `img - obj - eff = bg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Effect-Aware Layered Image Decomposition Exact Removal-Recovery Identity) (Python `0/0/0`, `60d596865b7425fe`):** exact-Q/integer verification.
