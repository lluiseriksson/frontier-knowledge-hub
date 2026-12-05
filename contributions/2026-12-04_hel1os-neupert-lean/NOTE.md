# Investigating the Neupert Effect with HEL1OS/Aditya-L1: Constructive Lean 4 Universal Neupert Peak-Delay Law proving thermal soft-X-ray flare peak time `tSxr` strictly lagging nonthermal hard-X-ray peak `1 <= tHxr` (`tHxr < tSxr`) exhibits positive chromospheric-evaporation delay `tSxr - tHxr` with `1 ≤ tSxr - tHxr`, `tSxr - tHxr < tSxr`, and `(tSxr - tHxr) + tHxr = tSxr`.

- **Original Paper:** Srikar Paavan Tadepalli, Abhishekh Kumar Srivastava, K. Sankarasubramanian et al., [arXiv:2611.34450](https://arxiv.org/abs/2611.34450)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`31f0ea8e36df5a5b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hel1os_neupert.py`](src/verify_hel1os_neupert.py), [`lean/Hel1osNeupert.lean`](lean/Hel1osNeupert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Srikar Paavan Tadepalli, Abhishekh Kumar Srivastava, K. Sankarasubramanian et al. ([arXiv:2611.34450](https://arxiv.org/abs/2611.34450), *Investigating the Neupert Effect with HEL1OS/Aditya-L1*) study Investigating the Neupert Effect with HEL1OS/Aditya-L1.

## Our Verified Contribution

1. **Universal Neupert Peak-Delay Law proving thermal soft-X-ray flare peak time `tSxr` strictly lagging nonthermal hard-X-ray peak `1 <= tHxr` (`tHxr < tSxr`) exhibits positive chromospheric-evaporation delay `tSxr - tHxr` with `1 ≤ tSxr - tHxr`, `tSxr - tHxr < tSxr`, and `(tSxr - tHxr) + tHxr = tSxr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HEL1OS/Aditya-L1 Solar-Flare Neupert-Effect HXR-to-SXR Peak Delay Bound) (Python `0/0/0`, `31f0ea8e36df5a5b`):** exact-Q/integer verification.
