# CP-MOPD: Consensus Policy-Guided Multimodal Multi-Expert On-Policy Distillation: Constructive Lean 4 Universal multi-expert consensus floor proving any weighted combination of two teacher experts each achieving at least score `m` (`m <= s1`, `m <= s2`) guarantees consensus score at least `(w1 + w2) * m` (`(w1 + w2) * m <= w1 * s1 + w2 * s2`)

- **Original Paper:** Qinxuan Wang, Shuo Tang, Zheyu Zhang, Yijing Yang, Han Shu, Chuang Wang, [arXiv:2612.01698](https://arxiv.org/abs/2612.01698)
- **Date (UTC):** 2026-12-04T09:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a787bd6bc5c72cfb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cpmopd_expert_cons.py`](src/verify_cpmopd_expert_cons.py), [`lean/CpmopdExpertCons.lean`](lean/CpmopdExpertCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qinxuan Wang, Shuo Tang, Zheyu Zhang, Yijing Yang, Han Shu, Chuang Wang ([arXiv:2612.01698](https://arxiv.org/abs/2612.01698), *CP-MOPD: Consensus Policy-Guided Multimodal Multi-Expert On-Policy Distillation*) study CP-MOPD: Consensus Policy-Guided Multimodal Multi-Expert On-Policy Distillation.

## Our Verified Contribution

1. **Universal multi-expert consensus floor proving any weighted combination of two teacher experts each achieving at least score `m` (`m <= s1`, `m <= s2`) guarantees consensus score at least `(w1 + w2) * m` (`(w1 + w2) * m <= w1 * s1 + w2 * s2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CP-MOPD Consensus Multi-Expert On-Policy Distillation Lower Bound) (Python `0/0/0`, `a787bd6bc5c72cfb`):** exact-Q/integer verification.
