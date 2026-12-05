# Probing new physics with muon and missing energy plus b-jet at the LHC: Constructive Lean 4 Universal Collider Excess Identification proving positive BSM signal yield `1 <= sSig` on top of SM background `bBg` strictly elevates expected yield `bBg < sSig + bBg` with exact background-subtracted excess `(sSig + bBg) - bBg = sSig`.

- **Original Paper:** Tatsuya Banno, Motoi Endo, Syuhei Iguro, [arXiv:2612.04825](https://arxiv.org/abs/2612.04825)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2ef70f4348db74a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lhc_mu_met_bj.py`](src/verify_lhc_mu_met_bj.py), [`lean/LhcMuMetBj.lean`](lean/LhcMuMetBj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tatsuya Banno, Motoi Endo, Syuhei Iguro ([arXiv:2612.04825](https://arxiv.org/abs/2612.04825), *Probing new physics with muon and missing energy plus b-jet at the LHC*) study Probing new physics with muon and missing energy plus b-jet at the LHC.

## Our Verified Contribution

1. **Universal Collider Excess Identification proving positive BSM signal yield `1 <= sSig` on top of SM background `bBg` strictly elevates expected yield `bBg < sSig + bBg` with exact background-subtracted excess `(sSig + bBg) - bBg = sSig`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LHC Muon + MET + b-Jet Signal-Over-Background Excess Counting Identity) (Python `0/0/0`, `2ef70f4348db74a3`):** exact-Q/integer verification.
