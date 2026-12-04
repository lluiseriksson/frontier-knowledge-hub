# Prediction-to-Pathway Tracing: Explainable Pan-Cancer Classification and Biological Interpretation of Transcriptomic Profiles: Constructive Lean 4 Universal 4-Pathway Attribution Completeness proving positive biological pathway attributions `p1 + p2 + p3 + p4 = tot` bound the dominant pathway `max p1 (max p2 (max p3 p4)) <= tot` and satisfy pigeonhole lower bound `tot <= 4 * max p1 (max p2 (max p3 p4))`

- **Original Paper:** Keniel Peart, Joanna Grundy, [arXiv:2612.05830](https://arxiv.org/abs/2612.05830)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b616984797755813`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pancancer_path.py`](src/verify_pancancer_path.py), [`lean/PancancerPath.lean`](lean/PancancerPath.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keniel Peart, Joanna Grundy ([arXiv:2612.05830](https://arxiv.org/abs/2612.05830), *Prediction-to-Pathway Tracing: Explainable Pan-Cancer Classification and Biological Interpretation of Transcriptomic Profiles*) study Prediction-to-Pathway Tracing: Explainable Pan-Cancer Classification and Biological Interpretation of Transcriptomic Profiles.

## Our Verified Contribution

1. **Universal 4-Pathway Attribution Completeness proving positive biological pathway attributions `p1 + p2 + p3 + p4 = tot` bound the dominant pathway `max p1 (max p2 (max p3 p4)) <= tot` and satisfy pigeonhole lower bound `tot <= 4 * max p1 (max p2 (max p3 p4))` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pan-Cancer Transcriptomic Prediction-to-Pathway Attribution Conservation) (Python `0/0/0`, `b616984797755813`):** exact-Q/integer verification.
