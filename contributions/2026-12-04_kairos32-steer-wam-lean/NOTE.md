# Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents: Constructive Lean 4 Universal pretraining-scale monotonicity proving expanding steerable world-action episodes (`e1 < e2`) at positive horizon `1 <= H` strictly expands embodied pretraining transitions (`e1 * H < e2 * H`)

- **Original Paper:** Shan You, Fei Wang, Wenhao Li, Ruixuan Zhang, Feng Lv, Qiming Zhang, [arXiv:2612.00978](https://arxiv.org/abs/2612.00978)
- **Date (UTC):** 2026-12-04T12:05:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a2dd3357f08815f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kairos32_steer_wam.py`](src/verify_kairos32_steer_wam.py), [`lean/Kairos32SteerWam.lean`](lean/Kairos32SteerWam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shan You, Fei Wang, Wenhao Li, Ruixuan Zhang, Feng Lv, Qiming Zhang ([arXiv:2612.00978](https://arxiv.org/abs/2612.00978), *Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents*) study Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents.

## Our Verified Contribution

1. **Universal pretraining-scale monotonicity proving expanding steerable world-action episodes (`e1 < e2`) at positive horizon `1 <= H` strictly expands embodied pretraining transitions (`e1 * H < e2 * H`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kairos3.2 World-Action Pretraining Corpus-Scale Monotonicity) (Python `0/0/0`, `5a2dd3357f08815f`):** exact-Q/integer verification.
