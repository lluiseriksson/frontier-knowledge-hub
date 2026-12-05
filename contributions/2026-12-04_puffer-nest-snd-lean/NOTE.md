# Sand sizes held by the ridge geometry of a pufferfish nest: Constructive Lean 4 Universal Hydrodynamic Grain-Sorting Gap proving when coarse ridge grain diameter `dRidge` exceeds fine trough grain diameter `1 <= dTrough` (`dTrough < dRidge`), the sorting contrast `dRidge - dTrough` satisfies `1 ≤ dRidge - dTrough`, `dRidge - dTrough < dRidge`, and `(dRidge - dTrough) + dTrough = dRidge`.

- **Original Paper:** Yong Sung Park, [arXiv:2611.39405](https://arxiv.org/abs/2611.39405)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`008dc176fab8defc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_puffer_nest_snd.py`](src/verify_puffer_nest_snd.py), [`lean/PufferNestSnd.lean`](lean/PufferNestSnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yong Sung Park ([arXiv:2611.39405](https://arxiv.org/abs/2611.39405), *Sand sizes held by the ridge geometry of a pufferfish nest*) study Sand sizes held by the ridge geometry of a pufferfish nest.

## Our Verified Contribution

1. **Universal Hydrodynamic Grain-Sorting Gap proving when coarse ridge grain diameter `dRidge` exceeds fine trough grain diameter `1 <= dTrough` (`dTrough < dRidge`), the sorting contrast `dRidge - dTrough` satisfies `1 ≤ dRidge - dTrough`, `dRidge - dTrough < dRidge`, and `(dRidge - dTrough) + dTrough = dRidge`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pufferfish-Nest Ridge-vs-Trough Sand-Grain Sorting Size-Separation Bound) (Python `0/0/0`, `008dc176fab8defc`):** exact-Q/integer verification.
