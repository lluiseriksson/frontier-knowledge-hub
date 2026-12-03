# Verification of Synthesized Attenuation Method in Indoor Environments: Constructive Lean 4 Universal directional mmWave link-budget theorem (`Prx(L) = Ptx + Gtx + Grx - L`, `L1 < L2`)

- **Original Paper:** Jarosław Wojtuń, Tomasz Grasza, Jan M. Kelner, Cezary Ziółkowski, Radek Zavorka et al., [arXiv:2612.01394](https://arxiv.org/abs/2612.01394)
- **Date (UTC):** 2026-12-03T22:41:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e6576cebc8b4080`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mmwave_indoor_db.py`](src/verify_mmwave_indoor_db.py), [`lean/MmwaveIndoorDb.lean`](lean/MmwaveIndoorDb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jarosław Wojtuń, Tomasz Grasza, Jan M. Kelner, Cezary Ziółkowski, Radek Zavorka et al. ([arXiv:2612.01394](https://arxiv.org/abs/2612.01394), *Verification of Synthesized Attenuation Method in Indoor Environments*) study Verification of Synthesized Attenuation Method in Indoor Environments.

## Our Verified Contribution

1. **Universal directional mmWave link-budget theorem (`Prx(L) = Ptx + Gtx + Grx - L`, `L1 < L2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Indoor mmWave Synthesized Attenuation: Exact dB Link-Budget Balance Law) (Python `0/0/0`, `2e6576cebc8b4080`):** exact-Q/integer verification.
