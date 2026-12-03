# Hyperuniformity & Delayed Yielding in Disordered Solids: Constructive Lean 4 Universal Delayed-Yielding Stored Elastic-Energy Gain Identity G*g2^2 - G*g1^2 = G*(g2 - g1)*(g2 + g1) > 0 & Zero-Axiom [] Kernel

- **Original Paper:** Zhiyuan Huang, Chonhei Lo, Erdal C. Oguz, Limei Xu, [arXiv:2612.03127](https://arxiv.org/abs/2612.03127)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b9372732f4c0b46`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hyperuniform_glass_yield.py`](src/verify_hyperuniform_glass_yield.py), [`lean/HyperuniformGlassYield.lean`](lean/HyperuniformGlassYield.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyuan Huang, Chonhei Lo, Erdal C. Oguz, and Limei Xu ([arXiv:2612.03127](https://arxiv.org/abs/2612.03127), *Hyperuniformity Disrupts Collective Softness and Delays Yielding in Disordered Solids*) demonstrate that suppressing long-wavelength density fluctuations fragments collective softness and delays yielding without crystallization.

## Our Verified Contribution

1. **Universal Delayed-Yielding Stored Elastic-Energy Gain Identity (`G > 0, 0 < g1 < g2 -> G*g2^2 - G*g1^2 = G*(g2 - g1)*(g2 + g1) > 0`) & Zero-Axiom `[]` `9/4x` Gain Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact elastic-energy storage gain from delayed yield strain.
2. **Exact-Q Delayed Yield Strain (`1/10 -> 3/20`, `9/4x` Elastic Energy) Audit (Python `0/0/0`):** certifies exact yield-energy gain.
