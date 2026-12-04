# Pareto-Optimal DD-Domain Pilot Reordering for OTFS-ISAC UAV Tracking: Constructive Lean 4 Universal DD-domain resource conservation proving for any delay-Doppler frame of size `M * N` with pilot-plus-guard overhead `g <= M * N`, usable data symbols satisfy `g + (M * N - g) = M * N`

- **Original Paper:** Tian Zhang, Zhirong Su, [arXiv:2612.01107](https://arxiv.org/abs/2612.01107)
- **Date (UTC):** 2026-12-04T12:05:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d310de7b80ec13db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_otfs_dd_pilot_grid.py`](src/verify_otfs_dd_pilot_grid.py), [`lean/OtfsDdPilotGrid.lean`](lean/OtfsDdPilotGrid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tian Zhang, Zhirong Su ([arXiv:2612.01107](https://arxiv.org/abs/2612.01107), *Pareto-Optimal DD-Domain Pilot Reordering for OTFS-ISAC UAV Tracking*) study Pareto-Optimal DD-Domain Pilot Reordering for OTFS-ISAC UAV Tracking.

## Our Verified Contribution

1. **Universal DD-domain resource conservation proving for any delay-Doppler frame of size `M * N` with pilot-plus-guard overhead `g <= M * N`, usable data symbols satisfy `g + (M * N - g) = M * N` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (OTFS-ISAC Delay-Doppler Resource-Grid Payload Conservation) (Python `0/0/0`, `d310de7b80ec13db`):** exact-Q/integer verification.
