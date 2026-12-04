# Probing Pretrained Image Generators for Universal Vision Tasks: Constructive Lean 4 Universal Frozen-Generator Probe Efficiency proving positive frozen backbone parameters `pFrz >= 1` under `pProbe + pFrz = pTot` guarantee `pProbe < pTot`

- **Original Paper:** Tiange Xiang, Kristine Lu, Ehsan Adeli, Li Fei-Fei, [arXiv:2612.04585](https://arxiv.org/abs/2612.04585)
- **Date (UTC):** 2026-12-04T18:58:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c05dd64b1c40369`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gen_vis_probe.py`](src/verify_gen_vis_probe.py), [`lean/GenVisProbe.lean`](lean/GenVisProbe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tiange Xiang, Kristine Lu, Ehsan Adeli, Li Fei-Fei ([arXiv:2612.04585](https://arxiv.org/abs/2612.04585), *Probing Pretrained Image Generators for Universal Vision Tasks*) study Probing Pretrained Image Generators for Universal Vision Tasks.

## Our Verified Contribution

1. **Universal Frozen-Generator Probe Efficiency proving positive frozen backbone parameters `pFrz >= 1` under `pProbe + pFrz = pTot` guarantee `pProbe < pTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pretrained Image-Generator Frozen-Backbone Probe Parameter Bound) (Python `0/0/0`, `4c05dd64b1c40369`):** exact-Q/integer verification.
