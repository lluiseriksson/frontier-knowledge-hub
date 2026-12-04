# SAGE-LabBench: A Hierarchical Benchmark for Bimanual Manipulation in Scientific Laboratory Workflows: Constructive Lean 4 Universal bimanual scheduling bound proving coordinated dual-arm execution time `max tL tR` never exceeds sequential single-arm execution time `tL + tR` (`max tL tR <= tL + tR`)

- **Original Paper:** Hongtao Zhang, Yili Tang, Jiarui Li, Zhangrui Zhao, Qing Hu, Yuan Gao, [arXiv:2612.01851](https://arxiv.org/abs/2612.01851)
- **Date (UTC):** 2026-12-04T09:44:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`77b48741bf8f62b6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sagelab_bimanual_sync.py`](src/verify_sagelab_bimanual_sync.py), [`lean/SagelabBimanualSync.lean`](lean/SagelabBimanualSync.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongtao Zhang, Yili Tang, Jiarui Li, Zhangrui Zhao, Qing Hu, Yuan Gao ([arXiv:2612.01851](https://arxiv.org/abs/2612.01851), *SAGE-LabBench: A Hierarchical Benchmark for Bimanual Manipulation in Scientific Laboratory Workflows*) study SAGE-LabBench: A Hierarchical Benchmark for Bimanual Manipulation in Scientific Laboratory Workflows.

## Our Verified Contribution

1. **Universal bimanual scheduling bound proving coordinated dual-arm execution time `max tL tR` never exceeds sequential single-arm execution time `tL + tR` (`max tL tR <= tL + tR`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SAGE-LabBench Bimanual Manipulation Makespan Dominance) (Python `0/0/0`, `77b48741bf8f62b6`):** exact-Q/integer verification.
