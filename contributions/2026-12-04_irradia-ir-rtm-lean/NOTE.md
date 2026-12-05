# IRRADIA: an Attention-based Neural emulation of Infrared Radiative Transfer Model for hyperspectral sensors: Constructive Lean 4 Universal Hyperspectral Channel Acceleration proving neural emulator cost `tNN < tRTM` across `1 <= nCh` infrared channels strictly cuts total radiance synthesis cost `nCh * tNN < nCh * tRTM` by exact savings `nCh * (tRTM - tNN)`.

- **Original Paper:** Simone Raciti, Michele Martinazzo, Giovanni De Cillis, Alberto Ortolani, Cristina Sgattoni, Stefano Della Fera, Tiziano Maestri, Guido Masiello, Alberto Carrassi, [arXiv:2612.05495](https://arxiv.org/abs/2612.05495)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`692d26715cf82cbc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_irradia_ir_rtm.py`](src/verify_irradia_ir_rtm.py), [`lean/IrradiaIrRtm.lean`](lean/IrradiaIrRtm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simone Raciti, Michele Martinazzo, Giovanni De Cillis, Alberto Ortolani, Cristina Sgattoni, Stefano Della Fera, Tiziano Maestri, Guido Masiello, Alberto Carrassi ([arXiv:2612.05495](https://arxiv.org/abs/2612.05495), *IRRADIA: an Attention-based Neural emulation of Infrared Radiative Transfer Model for hyperspectral sensors*) study IRRADIA: an Attention-based Neural emulation of Infrared Radiative Transfer Model for hyperspectral sensors.

## Our Verified Contribution

1. **Universal Hyperspectral Channel Acceleration proving neural emulator cost `tNN < tRTM` across `1 <= nCh` infrared channels strictly cuts total radiance synthesis cost `nCh * tNN < nCh * tRTM` by exact savings `nCh * (tRTM - tNN)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IRRADIA Hyperspectral Infrared Radiative-Transfer Emulation Speedup) (Python `0/0/0`, `692d26715cf82cbc`):** exact-Q/integer verification.
