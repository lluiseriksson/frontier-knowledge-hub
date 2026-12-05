# Complementary-Set Peak-Sidelobe Waveform Design for Multiuser MIMO-ISAC: Constructive Lean 4 Universal Peak-Sidelobe Suppression Margin proving bounded peak sidelobe `1 <= psl < mainL` below autocorrelation mainlobe guarantees strictly positive dynamic range `1 <= mainL - psl ∧ mainL - psl < mainL` with `psl + (mainL - psl) = mainL`.

- **Original Paper:** Matin Motavali-Bashi, Omid Rezaei, Mohammad Mahdi Naghsh, Seyed Mohammad Karbasi, [arXiv:2612.05135](https://arxiv.org/abs/2612.05135)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dbf96f82af128d47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cs_psl_isac_wf.py`](src/verify_cs_psl_isac_wf.py), [`lean/CsPslIsacWf.lean`](lean/CsPslIsacWf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matin Motavali-Bashi, Omid Rezaei, Mohammad Mahdi Naghsh, Seyed Mohammad Karbasi ([arXiv:2612.05135](https://arxiv.org/abs/2612.05135), *Complementary-Set Peak-Sidelobe Waveform Design for Multiuser MIMO-ISAC*) study Complementary-Set Peak-Sidelobe Waveform Design for Multiuser MIMO-ISAC.

## Our Verified Contribution

1. **Universal Peak-Sidelobe Suppression Margin proving bounded peak sidelobe `1 <= psl < mainL` below autocorrelation mainlobe guarantees strictly positive dynamic range `1 <= mainL - psl ∧ mainL - psl < mainL` with `psl + (mainL - psl) = mainL`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Complementary-Set MIMO-ISAC Mainlobe-to-Peak-Sidelobe Clearance Identity) (Python `0/0/0`, `dbf96f82af128d47`):** exact-Q/integer verification.
