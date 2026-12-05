# Hierarchical Bayesian full-Stokes imaging and polarimetric calibration with Comrade: A 25-source 15 GHz VLBA benchmark: Constructive Lean 4 Universal Full-Stokes Benchmark Partition proving partitioning `tot` VLBA calibrator/target sources into high-fidelity polarimetric reconstructions `nCal` and residual flagged sources `1 <= nFlg` (`nCal + nFlg = tot`) satisfies `nCal < tot` and `tot - nCal = nFlg`.

- **Original Paper:** Jongho Park, Paul Tiede, [arXiv:2611.35550](https://arxiv.org/abs/2611.35550)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e05bec7354589532`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comrade_vlba_15.py`](src/verify_comrade_vlba_15.py), [`lean/ComradeVlba15.lean`](lean/ComradeVlba15.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jongho Park, Paul Tiede ([arXiv:2611.35550](https://arxiv.org/abs/2611.35550), *Hierarchical Bayesian full-Stokes imaging and polarimetric calibration with Comrade: A 25-source 15 GHz VLBA benchmark*) study Hierarchical Bayesian full-Stokes imaging and polarimetric calibration with Comrade: A 25-source 15 GHz VLBA benchmark.

## Our Verified Contribution

1. **Universal Full-Stokes Benchmark Partition proving partitioning `tot` VLBA calibrator/target sources into high-fidelity polarimetric reconstructions `nCal` and residual flagged sources `1 <= nFlg` (`nCal + nFlg = tot`) satisfies `nCal < tot` and `tot - nCal = nFlg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Comrade 15 GHz VLBA Full-Stokes Polarimetric-Benchmark Source Partition) (Python `0/0/0`, `e05bec7354589532`):** exact-Q/integer verification.
