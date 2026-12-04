# AdaDual: Adaptive Dual Guidance for Constrained Discrete Diffusion: Constructive Lean 4 Universal dual-penalty monotonicity proving raising the dual multiplier (`l1 < l2`) on any positive constraint violation (`1 <= v`) strictly raises the penalized diffusion energy (`f + l1 * v < f + l2 * v`)

- **Original Paper:** Zhiheng Tan, Yuchen Liang, Zhengyang Luo, Liyue Shen, Ness B. Shroff, Yingbin Liang, [arXiv:2612.00816](https://arxiv.org/abs/2612.00816)
- **Date (UTC):** 2026-12-04T12:05:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`18b203bc7ed572a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adadual_disc_guid.py`](src/verify_adadual_disc_guid.py), [`lean/AdadualDiscGuid.lean`](lean/AdadualDiscGuid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiheng Tan, Yuchen Liang, Zhengyang Luo, Liyue Shen, Ness B. Shroff, Yingbin Liang ([arXiv:2612.00816](https://arxiv.org/abs/2612.00816), *AdaDual: Adaptive Dual Guidance for Constrained Discrete Diffusion*) study AdaDual: Adaptive Dual Guidance for Constrained Discrete Diffusion.

## Our Verified Contribution

1. **Universal dual-penalty monotonicity proving raising the dual multiplier (`l1 < l2`) on any positive constraint violation (`1 <= v`) strictly raises the penalized diffusion energy (`f + l1 * v < f + l2 * v`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdaDual Constrained Discrete-Diffusion Dual-Multiplier Monotonicity) (Python `0/0/0`, `18b203bc7ed572a2`):** exact-Q/integer verification.
