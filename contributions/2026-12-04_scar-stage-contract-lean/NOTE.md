# SCAR: Stage-Contracted Adaptation and Refinement of Executable Code Policies for Robot Manipulation: Constructive Lean 4 Universal stage-contract refinement proving fixing `1 <= r <= f` failed manipulation stages strictly decreases remaining failing contracts while conserving total stages (`f - r < f` and `(p + r) + (f - r) = p + f`)

- **Original Paper:** Zhifeng Rao, Xiaoyu Guo, Bo Ren, Zhen Tian, Min Wang, Mingkai Zheng, [arXiv:2612.01225](https://arxiv.org/abs/2612.01225)
- **Date (UTC):** 2026-12-04T09:45:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8378745e621b2b98`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scar_stage_contract.py`](src/verify_scar_stage_contract.py), [`lean/ScarStageContract.lean`](lean/ScarStageContract.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhifeng Rao, Xiaoyu Guo, Bo Ren, Zhen Tian, Min Wang, Mingkai Zheng ([arXiv:2612.01225](https://arxiv.org/abs/2612.01225), *SCAR: Stage-Contracted Adaptation and Refinement of Executable Code Policies for Robot Manipulation*) study SCAR: Stage-Contracted Adaptation and Refinement of Executable Code Policies for Robot Manipulation.

## Our Verified Contribution

1. **Universal stage-contract refinement proving fixing `1 <= r <= f` failed manipulation stages strictly decreases remaining failing contracts while conserving total stages (`f - r < f` and `(p + r) + (f - r) = p + f`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SCAR Stage-Contracted Executable Robot Policy Verification Partition) (Python `0/0/0`, `8378745e621b2b98`):** exact-Q/integer verification.
