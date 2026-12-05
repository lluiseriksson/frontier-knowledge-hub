# Transfer-Printed Photonic MEMS Switch Based on Multimode Interference: Constructive Lean 4 Universal 2x2 Optical Switch Power Conservation proving bar-port `pBar`, cross-port `pCrs < pBar`, and insertion loss `pIn - pBar - pCrs` conserve total optical power `pBar + pCrs + (pIn - pBar - pCrs) = pIn` with positive extinction gap `1 <= pBar - pCrs`.

- **Original Paper:** Marinus C. van der Maas, Jan Riegelmeyer, Carlos Errando-Herranz, Ryoichi Ishihara, [arXiv:2612.05466](https://arxiv.org/abs/2612.05466)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`52f33d7347f847db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mems_mmi_switch.py`](src/verify_mems_mmi_switch.py), [`lean/MemsMmiSwitch.lean`](lean/MemsMmiSwitch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marinus C. van der Maas, Jan Riegelmeyer, Carlos Errando-Herranz, Ryoichi Ishihara ([arXiv:2612.05466](https://arxiv.org/abs/2612.05466), *Transfer-Printed Photonic MEMS Switch Based on Multimode Interference*) study Transfer-Printed Photonic MEMS Switch Based on Multimode Interference.

## Our Verified Contribution

1. **Universal 2x2 Optical Switch Power Conservation proving bar-port `pBar`, cross-port `pCrs < pBar`, and insertion loss `pIn - pBar - pCrs` conserve total optical power `pBar + pCrs + (pIn - pBar - pCrs) = pIn` with positive extinction gap `1 <= pBar - pCrs`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Photonic MEMS Multimode Interference Switch Power Partition) (Python `0/0/0`, `52f33d7347f847db`):** exact-Q/integer verification.
