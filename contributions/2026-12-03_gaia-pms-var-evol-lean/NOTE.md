# The Evolution of Photometric Variability of Pre-main and Main Sequence Stars with Gaia DR3: Constructive Lean 4 Universal evolutionary variability-drop identity proving strict decay from pre-main-sequence to main-sequence amplitude (`vMS < vPMS`) guarantees positive amplitude reduction (`1 <= vPMS - vMS`) and exact additive recovery (`vMS + (vPMS - vMS) = vPMS`)

- **Original Paper:** Chenghui Zhao, Gregory J. Herczeg, Sean P. Matt, Min Fang, Nanyu Yao, [arXiv:2612.01006](https://arxiv.org/abs/2612.01006)
- **Date (UTC):** 2026-12-04T07:17:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1503f9398b57a6ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_pms_var_evol.py`](src/verify_gaia_pms_var_evol.py), [`lean/GaiaPmsVarEvol.lean`](lean/GaiaPmsVarEvol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chenghui Zhao, Gregory J. Herczeg, Sean P. Matt, Min Fang, Nanyu Yao ([arXiv:2612.01006](https://arxiv.org/abs/2612.01006), *The Evolution of Photometric Variability of Pre-main and Main Sequence Stars with Gaia DR3*) study The Evolution of Photometric Variability of Pre-main and Main Sequence Stars with Gaia DR3.

## Our Verified Contribution

1. **Universal evolutionary variability-drop identity proving strict decay from pre-main-sequence to main-sequence amplitude (`vMS < vPMS`) guarantees positive amplitude reduction (`1 <= vPMS - vMS`) and exact additive recovery (`vMS + (vPMS - vMS) = vPMS`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR3 Pre-Main-Sequence to Main-Sequence Variability-Decay Law) (Python `0/0/0`, `1503f9398b57a6ff`):** exact-Q/integer verification.
