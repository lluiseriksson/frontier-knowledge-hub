# Placement Matters: Retention-Aware Frequency-Support Windows for Fourier-Domain Parameter-Efficient Fine-Tuning: Constructive Lean 4 Universal Spectral-Window Support Conservation proving adapting only `kFreq` spectral coefficients while freezing `kFroz >= 1` base-retention modes (`kFreq + kFroz = nSpec`) strictly bounds trainable parameters `kFreq < nSpec ∧ nSpec - kFreq = kFroz`

- **Original Paper:** Likhith Gopisetty, [arXiv:2612.05180](https://arxiv.org/abs/2612.05180)
- **Date (UTC):** 2026-12-04T19:00:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac64fb4d59d30ea3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fourier_peft_win.py`](src/verify_fourier_peft_win.py), [`lean/FourierPeftWin.lean`](lean/FourierPeftWin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Likhith Gopisetty ([arXiv:2612.05180](https://arxiv.org/abs/2612.05180), *Placement Matters: Retention-Aware Frequency-Support Windows for Fourier-Domain Parameter-Efficient Fine-Tuning*) study Placement Matters: Retention-Aware Frequency-Support Windows for Fourier-Domain Parameter-Efficient Fine-Tuning.

## Our Verified Contribution

1. **Universal Spectral-Window Support Conservation proving adapting only `kFreq` spectral coefficients while freezing `kFroz >= 1` base-retention modes (`kFreq + kFroz = nSpec`) strictly bounds trainable parameters `kFreq < nSpec ∧ nSpec - kFreq = kFroz` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fourier-Domain PEFT Retention-Aware Frequency-Support Window Parameter Bound) (Python `0/0/0`, `ac64fb4d59d30ea3`):** exact-Q/integer verification.
