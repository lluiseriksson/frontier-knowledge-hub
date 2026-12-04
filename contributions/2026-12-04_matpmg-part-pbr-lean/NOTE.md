# Mat-PMG: Addressing Material Ambiguity in Object-Centric PBR Estimation via Part-aware Multimodal Guidance: Constructive Lean 4 Universal part-guided PBR decomposition proving refining an object into strictly more semantic parts (`p1 < p2`) with `1 <= c` material channels per part strictly expands per-part PBR parameterization (`p1 * c < p2 * c`)

- **Original Paper:** Guanlin Shen, Jingwei Huang, Hao Pan, Bin Wang, [arXiv:2612.01532](https://arxiv.org/abs/2612.01532)
- **Date (UTC):** 2026-12-04T09:45:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2ee2e9146f08d12e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_matpmg_part_pbr.py`](src/verify_matpmg_part_pbr.py), [`lean/MatpmgPartPbr.lean`](lean/MatpmgPartPbr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guanlin Shen, Jingwei Huang, Hao Pan, Bin Wang ([arXiv:2612.01532](https://arxiv.org/abs/2612.01532), *Mat-PMG: Addressing Material Ambiguity in Object-Centric PBR Estimation via Part-aware Multimodal Guidance*) study Mat-PMG: Addressing Material Ambiguity in Object-Centric PBR Estimation via Part-aware Multimodal Guidance.

## Our Verified Contribution

1. **Universal part-guided PBR decomposition proving refining an object into strictly more semantic parts (`p1 < p2`) with `1 <= c` material channels per part strictly expands per-part PBR parameterization (`p1 * c < p2 * c`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mat-PMG Part-Aware PBR Material-Parameter Scaling) (Python `0/0/0`, `2ee2e9146f08d12e`):** exact-Q/integer verification.
