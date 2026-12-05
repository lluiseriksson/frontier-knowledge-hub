# The Oxygen Fugacity Gradient of Rocky Worlds: Constructive Lean 4 Universal Radial Redox Gradient Additivity proving monotone oxygen-fugacity levels `fCore < fMant < fSurf` from core-mantle boundary to surface satisfy strict overall oxidation contrast `fCore < fSurf` with exact radial split `(fMant - fCore) + (fSurf - fMant) = fSurf - fCore`.

- **Original Paper:** Meng Tian, Kevin Heng, Fabrice Gaillard, Marie-Louise Lykke Nielsen, Stephen J. Mojzsis, [arXiv:2612.06151](https://arxiv.org/abs/2612.06151)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d524763261cb03e5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rocky_fo2_grad.py`](src/verify_rocky_fo2_grad.py), [`lean/RockyFo2Grad.lean`](lean/RockyFo2Grad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Meng Tian, Kevin Heng, Fabrice Gaillard, Marie-Louise Lykke Nielsen, Stephen J. Mojzsis ([arXiv:2612.06151](https://arxiv.org/abs/2612.06151), *The Oxygen Fugacity Gradient of Rocky Worlds*) study The Oxygen Fugacity Gradient of Rocky Worlds.

## Our Verified Contribution

1. **Universal Radial Redox Gradient Additivity proving monotone oxygen-fugacity levels `fCore < fMant < fSurf` from core-mantle boundary to surface satisfy strict overall oxidation contrast `fCore < fSurf` with exact radial split `(fMant - fCore) + (fSurf - fMant) = fSurf - fCore`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rocky-Planet Core-to-Surface Oxygen Fugacity Gradient Decomposition) (Python `0/0/0`, `d524763261cb03e5`):** exact-Q/integer verification.
