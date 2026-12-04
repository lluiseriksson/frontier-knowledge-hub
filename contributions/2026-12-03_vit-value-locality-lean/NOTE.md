# Value Locality in Specialized Vision Transformers: Constructive Lean 4 Universal value-locality reuse identity proving exploiting `h <= T` repeated activation values of unit compute `c` reduces specialized-ViT workload from `T * c` to `(T - h) * c`, saving exact `h * c`

- **Original Paper:** Daniel Stopel, Freddy Gabbay, [arXiv:2612.03809](https://arxiv.org/abs/2612.03809)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c859d88d54e9114f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vit_value_locality.py`](src/verify_vit_value_locality.py), [`lean/VitValueLocality.lean`](lean/VitValueLocality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Stopel, Freddy Gabbay ([arXiv:2612.03809](https://arxiv.org/abs/2612.03809), *Value Locality in Specialized Vision Transformers*) study Value Locality in Specialized Vision Transformers.

## Our Verified Contribution

1. **Universal value-locality reuse identity proving exploiting `h <= T` repeated activation values of unit compute `c` reduces specialized-ViT workload from `T * c` to `(T - h) * c`, saving exact `h * c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Specialized Vision Transformer Value-Locality Activation-Reuse Energy Savings) (Python `0/0/0`, `c859d88d54e9114f`):** exact-Q/integer verification.
