# CurbDrive: Curbing Residual Perturbation via Late-Stage Bounded Reliability Fusion for Safe End-to-End Driving: Constructive Lean 4 Universal bounded-residual steering safety proving clamping late-stage residual correction `r` within `[-cap, cap]` (`-cap <= r` and `r <= cap`) guarantees fused control `u + r` stays inside `[u - cap, u + cap]`

- **Original Paper:** Linxuan Fang, Tengyuan Liu, Zhiqiang Yan, Changyin Sun, Yao Yu, [arXiv:2612.01597](https://arxiv.org/abs/2612.01597)
- **Date (UTC):** 2026-12-04T09:45:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bdff4780796f9c9f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_curbdrive_rel_bnd.py`](src/verify_curbdrive_rel_bnd.py), [`lean/CurbdriveRelBnd.lean`](lean/CurbdriveRelBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linxuan Fang, Tengyuan Liu, Zhiqiang Yan, Changyin Sun, Yao Yu ([arXiv:2612.01597](https://arxiv.org/abs/2612.01597), *CurbDrive: Curbing Residual Perturbation via Late-Stage Bounded Reliability Fusion for Safe End-to-End Driving*) study CurbDrive: Curbing Residual Perturbation via Late-Stage Bounded Reliability Fusion for Safe End-to-End Driving.

## Our Verified Contribution

1. **Universal bounded-residual steering safety proving clamping late-stage residual correction `r` within `[-cap, cap]` (`-cap <= r` and `r <= cap`) guarantees fused control `u + r` stays inside `[u - cap, u + cap]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CurbDrive Bounded Residual-Perturbation Safety Envelope) (Python `0/0/0`, `bdff4780796f9c9f`):** exact-Q/integer verification.
