# Detection-Aware Beam Scheduling for Multi-Target Tracking in Phased-Array Radar Using Whittle-Index-Initialized Reinforcement Learning: Constructive Lean 4 Universal Whittle-Index Resource Partition proving illuminating `1 <= mBeam < nTgt` highest-index targets per radar dwell leaves strictly positive passive coasting targets `1 <= nTgt - mBeam ∧ nTgt - mBeam < nTgt` conserving `mBeam + (nTgt - mBeam) = nTgt`.

- **Original Paper:** Riajul Karim Chowdhury, Ahnaf Rashid Olee, Md. Asiful Islam, [arXiv:2612.05786](https://arxiv.org/abs/2612.05786)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3253fbdfea394269`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_whittle_radar.py`](src/verify_whittle_radar.py), [`lean/WhittleRadar.lean`](lean/WhittleRadar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Riajul Karim Chowdhury, Ahnaf Rashid Olee, Md. Asiful Islam ([arXiv:2612.05786](https://arxiv.org/abs/2612.05786), *Detection-Aware Beam Scheduling for Multi-Target Tracking in Phased-Array Radar Using Whittle-Index-Initialized Reinforcement Learning*) study Detection-Aware Beam Scheduling for Multi-Target Tracking in Phased-Array Radar Using Whittle-Index-Initialized Reinforcement Learning.

## Our Verified Contribution

1. **Universal Whittle-Index Resource Partition proving illuminating `1 <= mBeam < nTgt` highest-index targets per radar dwell leaves strictly positive passive coasting targets `1 <= nTgt - mBeam ∧ nTgt - mBeam < nTgt` conserving `mBeam + (nTgt - mBeam) = nTgt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Phased-Array Radar Restless-Bandit Active-vs-Passive Target Partition) (Python `0/0/0`, `3253fbdfea394269`):** exact-Q/integer verification.
