# End-to-End SIP-OFDM Neural Transceiver with Dual-Axis Time-Frequency Token Mixing for High-Mobility MIMO Systems: Constructive Lean 4 Universal inverse-Doppler coherence-time theorem (`Tc = C / fD`, `C > 0`, `0 < fD1 < fD2`)

- **Original Paper:** Zhaoxu Wang, Zhen Gao, Ziwei Wan, Li Qiao, Michail Matthaiou et al., [arXiv:2612.01297](https://arxiv.org/abs/2612.01297)
- **Date (UTC):** 2026-12-03T22:41:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`669fe7199cc24c38`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sip_ofdm_doppler.py`](src/verify_sip_ofdm_doppler.py), [`lean/SipOfdmDoppler.lean`](lean/SipOfdmDoppler.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaoxu Wang, Zhen Gao, Ziwei Wan, Li Qiao, Michail Matthaiou et al. ([arXiv:2612.01297](https://arxiv.org/abs/2612.01297), *End-to-End SIP-OFDM Neural Transceiver with Dual-Axis Time-Frequency Token Mixing for High-Mobility MIMO Systems*) study End-to-End SIP-OFDM Neural Transceiver with Dual-Axis Time-Frequency Token Mixing for High-Mobility MIMO Systems.

## Our Verified Contribution

1. **Universal inverse-Doppler coherence-time theorem (`Tc = C / fD`, `C > 0`, `0 < fD1 < fD2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Mobility MIMO `SIP-OFDM`: Inverse-Doppler Coherence-Time Law) (Python `0/0/0`, `669fe7199cc24c38`):** exact-Q/integer verification.
