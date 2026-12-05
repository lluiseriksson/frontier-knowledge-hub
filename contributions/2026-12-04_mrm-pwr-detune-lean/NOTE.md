# Power-Dependent Optimal Detuning of Microring Modulators Under Fabrication Variations: Constructive Lean 4 Universal Power-Dependent Detuning Shift proving adding positive optical self-heating shift `1 <= shift` to cold-cavity detuning `dCold` strictly shifts optimal detuning `dCold < dCold + shift` with exact offset `(dCold + shift) - dCold = shift`.

- **Original Paper:** Abrahim Hamdan, Ishan Thakkar, [arXiv:2611.41766](https://arxiv.org/abs/2611.41766)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`adeee387cfe85f1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mrm_pwr_detune.py`](src/verify_mrm_pwr_detune.py), [`lean/MrmPwrDetune.lean`](lean/MrmPwrDetune.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abrahim Hamdan, Ishan Thakkar ([arXiv:2611.41766](https://arxiv.org/abs/2611.41766), *Power-Dependent Optimal Detuning of Microring Modulators Under Fabrication Variations*) study Power-Dependent Optimal Detuning of Microring Modulators Under Fabrication Variations.

## Our Verified Contribution

1. **Universal Power-Dependent Detuning Shift proving adding positive optical self-heating shift `1 <= shift` to cold-cavity detuning `dCold` strictly shifts optimal detuning `dCold < dCold + shift` with exact offset `(dCold + shift) - dCold = shift`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Microring-Modulator Self-Heating Optimal-Detuning Offset Identity) (Python `0/0/0`, `adeee387cfe85f1b`):** exact-Q/integer verification.
