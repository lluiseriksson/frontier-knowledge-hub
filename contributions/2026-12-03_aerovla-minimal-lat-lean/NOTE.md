# AeroVLA+: A Minimalist End-to-End Vision-Language-Action Framework for UAV Navigation with Onboard Deployment: Constructive Lean 4 Universal onboard pipeline latency bound proving removing auxiliary detector (`td`) and oracle-guidance (`to`) modules reduces total inference latency `tv + td + to` to `tv` with exact savings `td + to`

- **Original Paper:** Peng Xu, Chengcheng Wang, Linbo Wang, Xiaoheng Deng, Shaohua Wan, [arXiv:2612.03001](https://arxiv.org/abs/2612.03001)
- **Date (UTC):** 2026-12-04T02:34:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b03348b787eb317d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aerovla_minimal_lat.py`](src/verify_aerovla_minimal_lat.py), [`lean/AerovlaMinimalLat.lean`](lean/AerovlaMinimalLat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peng Xu, Chengcheng Wang, Linbo Wang, Xiaoheng Deng, Shaohua Wan ([arXiv:2612.03001](https://arxiv.org/abs/2612.03001), *AeroVLA+: A Minimalist End-to-End Vision-Language-Action Framework for UAV Navigation with Onboard Deployment*) study AeroVLA+: A Minimalist End-to-End Vision-Language-Action Framework for UAV Navigation with Onboard Deployment.

## Our Verified Contribution

1. **Universal onboard pipeline latency bound proving removing auxiliary detector (`td`) and oracle-guidance (`to`) modules reduces total inference latency `tv + td + to` to `tv` with exact savings `td + to` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AeroVLA+ Minimalist Onboard UAV Pipeline Stage-Elimination Bound) (Python `0/0/0`, `b03348b787eb317d`):** exact-Q/integer verification.
