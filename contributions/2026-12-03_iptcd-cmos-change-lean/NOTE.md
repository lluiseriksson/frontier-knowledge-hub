# IPTCD: A CMOS Image Sensor Architecture for In-Pixel Temporal Change Detection: Constructive Lean 4 Universal in-pixel change-detection readout-reduction theorem (`Nchg + Nstat = Npix`)

- **Original Paper:** Md Rahatul Islam Udoy, Cagan Ikikardes, Sumeet Kumar Gupta, Deep Jariwala, Ahmedullah Aziz, [arXiv:2612.04238](https://arxiv.org/abs/2612.04238)
- **Date (UTC):** 2026-12-03T22:41:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cb6f47158c74a9a6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_iptcd_cmos_change.py`](src/verify_iptcd_cmos_change.py), [`lean/IptcdCmosChange.lean`](lean/IptcdCmosChange.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Md Rahatul Islam Udoy, Cagan Ikikardes, Sumeet Kumar Gupta, Deep Jariwala, Ahmedullah Aziz ([arXiv:2612.04238](https://arxiv.org/abs/2612.04238), *IPTCD: A CMOS Image Sensor Architecture for In-Pixel Temporal Change Detection*) study IPTCD: A CMOS Image Sensor Architecture for In-Pixel Temporal Change Detection.

## Our Verified Contribution

1. **Universal in-pixel change-detection readout-reduction theorem (`Nchg + Nstat = Npix`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`IPTCD` In-Pixel Temporal Change-Detection CMOS Sensor: Bandwidth-Savings Partition) (Python `0/0/0`, `cb6f47158c74a9a6`):** exact-Q/integer verification.
