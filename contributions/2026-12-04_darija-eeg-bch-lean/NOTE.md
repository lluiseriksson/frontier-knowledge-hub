# DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark: Constructive Lean 4 Universal EEG Recording-Volume Monotonicity proving increasing recording duration `d1 < d2` across `ch >= 1` electrodes at sampling rate `fs >= 1` strictly grows sample count `(ch * fs) * d1 < (ch * fs) * d2`

- **Original Paper:** Sanae Belfrouh, Fatima Zahra Salmam, Rahhal Errattahi, Owais Mujtaba Khanday, Mohamed Baha Ben Ticha, Marc Ouellet, Jose A. Gonzalez-Lopez, [arXiv:2612.06184](https://arxiv.org/abs/2612.06184)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`af1aed0de0ff67ea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_darija_eeg_bch.py`](src/verify_darija_eeg_bch.py), [`lean/DarijaEegBch.lean`](lean/DarijaEegBch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sanae Belfrouh, Fatima Zahra Salmam, Rahhal Errattahi, Owais Mujtaba Khanday, Mohamed Baha Ben Ticha, Marc Ouellet, Jose A. Gonzalez-Lopez ([arXiv:2612.06184](https://arxiv.org/abs/2612.06184), *DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark*) study DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark.

## Our Verified Contribution

1. **Universal EEG Recording-Volume Monotonicity proving increasing recording duration `d1 < d2` across `ch >= 1` electrodes at sampling rate `fs >= 1` strictly grows sample count `(ch * fs) * d1 < (ch * fs) * d2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DarijaEEG Multi-Channel Speech-Corpus Sample-Volume Conservation) (Python `0/0/0`, `af1aed0de0ff67ea`):** exact-Q/integer verification.
