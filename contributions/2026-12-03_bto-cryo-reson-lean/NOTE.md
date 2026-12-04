# Characterization of Barium Titanate Acoustic Resonators for Cryogenic Applications: Constructive Lean 4 Universal resonator `f * Q` enhancement law proving cryogenic loss suppression (`qRoom < qCryo`) strictly increases the acoustic `f * Q` product at every positive resonance frequency `1 <= f0` (`f0 * qRoom < f0 * qCryo`)

- **Original Paper:** Vivek Tallavajhula, Ian Anderson, Agham B. Posadas, Alexander A. Demkov, Ruochen Lu, [arXiv:2612.00804](https://arxiv.org/abs/2612.00804)
- **Date (UTC):** 2026-12-04T07:17:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2dd25605fb0f341d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bto_cryo_reson.py`](src/verify_bto_cryo_reson.py), [`lean/BtoCryoReson.lean`](lean/BtoCryoReson.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vivek Tallavajhula, Ian Anderson, Agham B. Posadas, Alexander A. Demkov, Ruochen Lu ([arXiv:2612.00804](https://arxiv.org/abs/2612.00804), *Characterization of Barium Titanate Acoustic Resonators for Cryogenic Applications*) study Characterization of Barium Titanate Acoustic Resonators for Cryogenic Applications.

## Our Verified Contribution

1. **Universal resonator `f * Q` enhancement law proving cryogenic loss suppression (`qRoom < qCryo`) strictly increases the acoustic `f * Q` product at every positive resonance frequency `1 <= f0` (`f0 * qRoom < f0 * qCryo`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cryogenic Barium-Titanate Acoustic-Resonator fQ Figure-of-Merit Gain) (Python `0/0/0`, `2dd25605fb0f341d`):** exact-Q/integer verification.
