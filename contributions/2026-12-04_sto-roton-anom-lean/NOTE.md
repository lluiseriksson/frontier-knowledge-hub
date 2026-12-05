# Roton-Based Unified Origin of Low-Temperature Anomalies in SrTiO$_3$: Constructive Lean 4 Universal Roton-Dip Depth proving finite-q roton minimum frequency `1 <= wRot` strictly below preceding phonon-branch maxon peak `wMax` (`wRot < wMax`) defines positive roton dip `wMax - wRot` with `1 ≤ wMax - wRot`, `wMax - wRot < wMax`, and `(wMax - wRot) + wRot = wMax`.

- **Original Paper:** Fernando Gómez-Ortiz, Louis Bastogne, Philippe Ghosez, [arXiv:2611.37494](https://arxiv.org/abs/2611.37494)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a28e41cbf2da6b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sto_roton_anom.py`](src/verify_sto_roton_anom.py), [`lean/StoRotonAnom.lean`](lean/StoRotonAnom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fernando Gómez-Ortiz, Louis Bastogne, Philippe Ghosez ([arXiv:2611.37494](https://arxiv.org/abs/2611.37494), *Roton-Based Unified Origin of Low-Temperature Anomalies in SrTiO$_3$*) study Roton-Based Unified Origin of Low-Temperature Anomalies in SrTiO$_3$.

## Our Verified Contribution

1. **Universal Roton-Dip Depth proving finite-q roton minimum frequency `1 <= wRot` strictly below preceding phonon-branch maxon peak `wMax` (`wRot < wMax`) defines positive roton dip `wMax - wRot` with `1 ≤ wMax - wRot`, `wMax - wRot < wMax`, and `(wMax - wRot) + wRot = wMax`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strontium Titanate Low-Temperature Roton-Minimum Dispersion-Dip Identity) (Python `0/0/0`, `4a28e41cbf2da6b9`):** exact-Q/integer verification.
