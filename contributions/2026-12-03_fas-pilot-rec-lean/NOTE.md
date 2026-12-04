# Pilot-Efficient Channel Reconstruction and Port Selection for Multi-User Fluid Antenna Systems: Constructive Lean 4 Universal pilot-overhead savings proving probing `pObs < pAll` sparse ports per fluid antenna strictly cuts aggregate multi-user channel estimation overhead across `1 <= U` users (`U * pObs < U * pAll`)

- **Original Paper:** Tharindu D. Thilakarathna, Peter J. Smith, Himal A. Suraweera, Margreta Kuijper, Thusara C. Mithrasena, Rajitha Senanayake, [arXiv:2612.01213](https://arxiv.org/abs/2612.01213)
- **Date (UTC):** 2026-12-04T07:17:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`75f8dac75d764c4e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fas_pilot_rec.py`](src/verify_fas_pilot_rec.py), [`lean/FasPilotRec.lean`](lean/FasPilotRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tharindu D. Thilakarathna, Peter J. Smith, Himal A. Suraweera, Margreta Kuijper, Thusara C. Mithrasena, Rajitha Senanayake ([arXiv:2612.01213](https://arxiv.org/abs/2612.01213), *Pilot-Efficient Channel Reconstruction and Port Selection for Multi-User Fluid Antenna Systems*) study Pilot-Efficient Channel Reconstruction and Port Selection for Multi-User Fluid Antenna Systems.

## Our Verified Contribution

1. **Universal pilot-overhead savings proving probing `pObs < pAll` sparse ports per fluid antenna strictly cuts aggregate multi-user channel estimation overhead across `1 <= U` users (`U * pObs < U * pAll`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-User Fluid-Antenna System Sparse Pilot-Probing Overhead Dominance) (Python `0/0/0`, `75f8dac75d764c4e`):** exact-Q/integer verification.
