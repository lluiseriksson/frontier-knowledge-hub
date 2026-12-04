# The Harm Audits Can't See: How Reward-Model Bias Reaches Users: Constructive Lean 4 Universal audit-underestimation bound proving any nonzero unmeasured reward-model bias harm (`1 <= hUnseen`) forces total downstream user harm strictly above audited harm (`hSeen < hSeen + hUnseen`)

- **Original Paper:** Xiaoyang Wang, Tianrui Wang, Christopher C. Yang, [arXiv:2612.02240](https://arxiv.org/abs/2612.02240)
- **Date (UTC):** 2026-12-04T09:44:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7b950c05d0eb91b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rm_bias_unseen.py`](src/verify_rm_bias_unseen.py), [`lean/RmBiasUnseen.lean`](lean/RmBiasUnseen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyang Wang, Tianrui Wang, Christopher C. Yang ([arXiv:2612.02240](https://arxiv.org/abs/2612.02240), *The Harm Audits Can't See: How Reward-Model Bias Reaches Users*) study The Harm Audits Can't See: How Reward-Model Bias Reaches Users.

## Our Verified Contribution

1. **Universal audit-underestimation bound proving any nonzero unmeasured reward-model bias harm (`1 <= hUnseen`) forces total downstream user harm strictly above audited harm (`hSeen < hSeen + hUnseen`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reward-Model Bias Unseen-User-Harm Audit-Blindspot Law) (Python `0/0/0`, `d7b950c05d0eb91b`):** exact-Q/integer verification.
