# Explicit Flexibility Provision by Energy Communities: Envelope Quantification, Optimal Offering, and Activation: Constructive Lean 4 Universal Flexibility-Envelope Partition proving any feasible dispatch `pMin <= pAct <= pMax` satisfies `pMin <= pMax` with exact downward+upward reserve sum `(pAct - pMin) + (pMax - pAct) = pMax - pMin`

- **Original Paper:** Wicak Ananduta, Hossein Fani, Tom Cuypers, Anibal Sanjab, [arXiv:2612.05342](https://arxiv.org/abs/2612.05342)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4b0e1faffee22bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_energy_comm_flex.py`](src/verify_energy_comm_flex.py), [`lean/EnergyCommFlex.lean`](lean/EnergyCommFlex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wicak Ananduta, Hossein Fani, Tom Cuypers, Anibal Sanjab ([arXiv:2612.05342](https://arxiv.org/abs/2612.05342), *Explicit Flexibility Provision by Energy Communities: Envelope Quantification, Optimal Offering, and Activation*) study Explicit Flexibility Provision by Energy Communities: Envelope Quantification, Optimal Offering, and Activation.

## Our Verified Contribution

1. **Universal Flexibility-Envelope Partition proving any feasible dispatch `pMin <= pAct <= pMax` satisfies `pMin <= pMax` with exact downward+upward reserve sum `(pAct - pMin) + (pMax - pAct) = pMax - pMin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Energy-Community Flexibility Envelope Headroom Conservation) (Python `0/0/0`, `a4b0e1faffee22bb`):** exact-Q/integer verification.
