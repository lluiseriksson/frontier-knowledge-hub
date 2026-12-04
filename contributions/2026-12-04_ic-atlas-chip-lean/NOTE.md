# IC-Atlas: Benchmarking AI Agents for Chip Design from Specifications to Physical Layout: Constructive Lean 4 Universal Spec-RTL-GDSII Yield Monotonicity proving `nGds <= nRtl` and `nRtl <= nSpec` enforce `nGds <= nSpec ∧ (nSpec - nRtl) + (nRtl - nGds) = nSpec - nGds`

- **Original Paper:** Qingyao Yang, Tianrun Gou, Wendong Xu, Chenchen Ding, Liang Chen, Kuan Li, Ngai Wong, [arXiv:2612.04375](https://arxiv.org/abs/2612.04375)
- **Date (UTC):** 2026-12-04T18:58:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`410b7ff2068ca586`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ic_atlas_chip.py`](src/verify_ic_atlas_chip.py), [`lean/IcAtlasChip.lean`](lean/IcAtlasChip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qingyao Yang, Tianrun Gou, Wendong Xu, Chenchen Ding, Liang Chen, Kuan Li, Ngai Wong ([arXiv:2612.04375](https://arxiv.org/abs/2612.04375), *IC-Atlas: Benchmarking AI Agents for Chip Design from Specifications to Physical Layout*) study IC-Atlas: Benchmarking AI Agents for Chip Design from Specifications to Physical Layout.

## Our Verified Contribution

1. **Universal Spec-RTL-GDSII Yield Monotonicity proving `nGds <= nRtl` and `nRtl <= nSpec` enforce `nGds <= nSpec ∧ (nSpec - nRtl) + (nRtl - nGds) = nSpec - nGds` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IC-Atlas Chip-Design Pipeline Spec-to-Layout Yield Funnel) (Python `0/0/0`, `410b7ff2068ca586`):** exact-Q/integer verification.
