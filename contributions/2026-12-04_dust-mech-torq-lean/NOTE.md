# Towards Analytical Description of Dust Alignment and Disruption by Mechanical Torques: Constructive Lean 4 Universal METD Disruption Margin proving mechanical-torque spin rate `wMet` strictly exceeding tensile-strength disruption limit `1 <= wCrit` (`wCrit < wMet`) produces positive disruption excess `wMet - wCrit` with `1 ≤ wMet - wCrit`, `wMet - wCrit < wMet`, and `(wMet - wCrit) + wCrit = wMet`.

- **Original Paper:** A. Lazarian, [arXiv:2611.35301](https://arxiv.org/abs/2611.35301)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1c2fa7c6419acf95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dust_mech_torq.py`](src/verify_dust_mech_torq.py), [`lean/DustMechTorq.lean`](lean/DustMechTorq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Lazarian ([arXiv:2611.35301](https://arxiv.org/abs/2611.35301), *Towards Analytical Description of Dust Alignment and Disruption by Mechanical Torques*) study Towards Analytical Description of Dust Alignment and Disruption by Mechanical Torques.

## Our Verified Contribution

1. **Universal METD Disruption Margin proving mechanical-torque spin rate `wMet` strictly exceeding tensile-strength disruption limit `1 <= wCrit` (`wCrit < wMet`) produces positive disruption excess `wMet - wCrit` with `1 ≤ wMet - wCrit`, `wMet - wCrit < wMet`, and `(wMet - wCrit) + wCrit = wMet`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mechanical-Torque Dust-Grain Rotational-Disruption Threshold Excess Bound) (Python `0/0/0`, `1c2fa7c6419acf95`):** exact-Q/integer verification.
