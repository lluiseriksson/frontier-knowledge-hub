# ALMA-FACTS I: The Fundamental CO J=1-0 Transition Survey: Constructive Lean 4 Universal CO `J -> J-1` Rotational Transition Identity proving rigid-rotor energy difference `J * (J + 1) - (J - 1) * J` equals exact `2 * J` for all `1 <= J`, with even parity `(2 * J) % 2 = 0` (`J = 1 -> 2B` for `CO J = 1-0`).

- **Original Paper:** Jin Koda, Fumi Egusa, Akihiko Hirota, Shinya Komugi, Amanda M Lee, Fumiya Maeda, Tsuyoshi Sawada, [arXiv:2612.05962](https://arxiv.org/abs/2612.05962)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`385c623e33619e12`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alma_co10_fact.py`](src/verify_alma_co10_fact.py), [`lean/AlmaCo10Fact.lean`](lean/AlmaCo10Fact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jin Koda, Fumi Egusa, Akihiko Hirota, Shinya Komugi, Amanda M Lee, Fumiya Maeda, Tsuyoshi Sawada ([arXiv:2612.05962](https://arxiv.org/abs/2612.05962), *ALMA-FACTS I: The Fundamental CO J=1-0 Transition Survey*) study ALMA-FACTS I: The Fundamental CO J=1-0 Transition Survey.

## Our Verified Contribution

1. **Universal CO `J -> J-1` Rotational Transition Identity proving rigid-rotor energy difference `J * (J + 1) - (J - 1) * J` equals exact `2 * J` for all `1 <= J`, with even parity `(2 * J) % 2 = 0` (`J = 1 -> 2B` for `CO J = 1-0`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CO Rotational Ladder Rigid-Rotor Transition-Frequency Identity) (Python `0/0/0`, `385c623e33619e12`):** exact-Q/integer verification.
