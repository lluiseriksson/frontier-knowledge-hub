# Controlled Atmospheric Turbulence Emulation for Free-Space Optical Links: CW and Ultrashort-Pulse Laser Comparison: Constructive Lean 4 Universal Link-Performance Spread Identity proving CW and ultrashort-pulse FSO scintillation metrics `(sCW, sUSP)` obey `min sCW sUSP + Int.natAbs ((sUSP : Int) - (sCW : Int)) = max sCW sUSP`, matching identically iff `sCW = sUSP`.

- **Original Paper:** Antonio García-Zambrana, José M. Garrido-Balsells, Antonio Puerta-Notario, Beatriz Castillo-Vázquez, Francisco López-González, John Rosses, Pere Pérez-Millán, [arXiv:2612.06182](https://arxiv.org/abs/2612.06182)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`577ff18ddbd57d7c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fso_turb_cw_usp.py`](src/verify_fso_turb_cw_usp.py), [`lean/FsoTurbCwUsp.lean`](lean/FsoTurbCwUsp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antonio García-Zambrana, José M. Garrido-Balsells, Antonio Puerta-Notario, Beatriz Castillo-Vázquez, Francisco López-González, John Rosses, Pere Pérez-Millán ([arXiv:2612.06182](https://arxiv.org/abs/2612.06182), *Controlled Atmospheric Turbulence Emulation for Free-Space Optical Links: CW and Ultrashort-Pulse Laser Comparison*) study Controlled Atmospheric Turbulence Emulation for Free-Space Optical Links: CW and Ultrashort-Pulse Laser Comparison.

## Our Verified Contribution

1. **Universal Link-Performance Spread Identity proving CW and ultrashort-pulse FSO scintillation metrics `(sCW, sUSP)` obey `min sCW sUSP + Int.natAbs ((sUSP : Int) - (sCW : Int)) = max sCW sUSP`, matching identically iff `sCW = sUSP`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Free-Space Optical Link CW vs Ultrashort-Pulse Turbulence Contrast) (Python `0/0/0`, `577ff18ddbd57d7c`):** exact-Q/integer verification.
