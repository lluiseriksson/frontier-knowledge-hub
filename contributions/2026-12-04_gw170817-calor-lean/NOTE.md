# A Calorimetric Framework for Energy Partition in GW170817/GRB 170817A: Constructive Lean 4 Universal Tri-Channel GRB Calorimetry proving total outflow budget `eTot = eJet + eCoc + eRad` with prompt/afterglow radiated share `1 <= eRad` satisfies `eJet + eCoc < eTot` and `eTot - (eJet + eCoc) = eRad`.

- **Original Paper:** Rupam Samanta, Shabnam Iyyani, Surya Vamshi Allada, [arXiv:2611.38684](https://arxiv.org/abs/2611.38684)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9fd89936ecb74c4f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gw170817_calor.py`](src/verify_gw170817_calor.py), [`lean/Gw170817Calor.lean`](lean/Gw170817Calor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rupam Samanta, Shabnam Iyyani, Surya Vamshi Allada ([arXiv:2611.38684](https://arxiv.org/abs/2611.38684), *A Calorimetric Framework for Energy Partition in GW170817/GRB 170817A*) study A Calorimetric Framework for Energy Partition in GW170817/GRB 170817A.

## Our Verified Contribution

1. **Universal Tri-Channel GRB Calorimetry proving total outflow budget `eTot = eJet + eCoc + eRad` with prompt/afterglow radiated share `1 <= eRad` satisfies `eJet + eCoc < eTot` and `eTot - (eJet + eCoc) = eRad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GW170817/GRB 170817A Jet-Cocoon-Radiated Calorimetric Energy Conservation) (Python `0/0/0`, `9fd89936ecb74c4f`):** exact-Q/integer verification.
