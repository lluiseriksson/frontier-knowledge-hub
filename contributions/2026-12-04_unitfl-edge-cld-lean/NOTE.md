# UnitFL: Low-Latency Heterogeneous Federated Learning across the Edge-Cloud Continuum: Constructive Lean 4 Universal Edge-Cloud FL Round Bound proving parallel synchronous FL round duration `max (max tE1 tE2) tCld` is bounded below by every participant's latency and bounded above by sequential sum `tE1 + tE2 + tCld`

- **Original Paper:** Vid Rebol, Dragi Kimovski, [arXiv:2612.05426](https://arxiv.org/abs/2612.05426)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`624da1473fc85897`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unitfl_edge_cld.py`](src/verify_unitfl_edge_cld.py), [`lean/UnitflEdgeCld.lean`](lean/UnitflEdgeCld.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vid Rebol, Dragi Kimovski ([arXiv:2612.05426](https://arxiv.org/abs/2612.05426), *UnitFL: Low-Latency Heterogeneous Federated Learning across the Edge-Cloud Continuum*) study UnitFL: Low-Latency Heterogeneous Federated Learning across the Edge-Cloud Continuum.

## Our Verified Contribution

1. **Universal Edge-Cloud FL Round Bound proving parallel synchronous FL round duration `max (max tE1 tE2) tCld` is bounded below by every participant's latency and bounded above by sequential sum `tE1 + tE2 + tCld` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UnitFL Heterogeneous Edge-Cloud Federated Round Synchronization Makespan Bound) (Python `0/0/0`, `624da1473fc85897`):** exact-Q/integer verification.
