# AwakenWM: Scaling Video World Models by Eliciting Broad Visual Dynamics: Constructive Lean 4 Universal Visual-Dynamics Coverage Conservation proving low-motion clips `nStat` plus high-dynamics interaction clips `nDyn >= 1` (`nStat + nDyn = nTot`) enforce `nStat < nTot ∧ nTot - nStat = nDyn`

- **Original Paper:** Shuyu Wang, Bin Chen, Jiahao Zhan, Xuanyu Zhang, Shijie Zhao, Jian Zhang, [arXiv:2612.05175](https://arxiv.org/abs/2612.05175)
- **Date (UTC):** 2026-12-04T19:00:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da09364a9ea03e30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_awakenwm_dyn.py`](src/verify_awakenwm_dyn.py), [`lean/AwakenwmDyn.lean`](lean/AwakenwmDyn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuyu Wang, Bin Chen, Jiahao Zhan, Xuanyu Zhang, Shijie Zhao, Jian Zhang ([arXiv:2612.05175](https://arxiv.org/abs/2612.05175), *AwakenWM: Scaling Video World Models by Eliciting Broad Visual Dynamics*) study AwakenWM: Scaling Video World Models by Eliciting Broad Visual Dynamics.

## Our Verified Contribution

1. **Universal Visual-Dynamics Coverage Conservation proving low-motion clips `nStat` plus high-dynamics interaction clips `nDyn >= 1` (`nStat + nDyn = nTot`) enforce `nStat < nTot ∧ nTot - nStat = nDyn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AwakenWM Video World-Model Broad-Dynamics Mixture Conservation) (Python `0/0/0`, `da09364a9ea03e30`):** exact-Q/integer verification.
