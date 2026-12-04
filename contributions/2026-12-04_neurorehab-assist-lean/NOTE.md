# Exploring Factors in Physical Therapist-Patient Interaction for Neurorehabilitation Robotics: Constructive Lean 4 Universal assist-as-needed load sharing proving increasing patient voluntary effort by `d <= fRob` lowers required robotic assistance by exact `d` while maintaining total task force (`(fPat + d) + (fRob - d) = fPat + fRob`)

- **Original Paper:** Jia Quan Loh, Vincent Crocher, Marlena Klaic, Denny Oetomo, Ying Tan, [arXiv:2612.01101](https://arxiv.org/abs/2612.01101)
- **Date (UTC):** 2026-12-04T12:05:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`afb3ebf25f5a7dbf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neurorehab_assist.py`](src/verify_neurorehab_assist.py), [`lean/NeurorehabAssist.lean`](lean/NeurorehabAssist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jia Quan Loh, Vincent Crocher, Marlena Klaic, Denny Oetomo, Ying Tan ([arXiv:2612.01101](https://arxiv.org/abs/2612.01101), *Exploring Factors in Physical Therapist-Patient Interaction for Neurorehabilitation Robotics*) study Exploring Factors in Physical Therapist-Patient Interaction for Neurorehabilitation Robotics.

## Our Verified Contribution

1. **Universal assist-as-needed load sharing proving increasing patient voluntary effort by `d <= fRob` lowers required robotic assistance by exact `d` while maintaining total task force (`(fPat + d) + (fRob - d) = fPat + fRob`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neurorehabilitation Assist-as-Needed Patient-Robot Force Conservation) (Python `0/0/0`, `afb3ebf25f5a7dbf`):** exact-Q/integer verification.
