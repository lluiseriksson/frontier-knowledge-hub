# Robust and parallel semi-device-independent self-testing of distinct quantum states: Constructive Lean 4 Universal Split Conservation proving certified faithful state score `wCert` and residual noise tolerance `1 <= wTol` summing to `wCert + wTol = wTot` satisfies `wCert < nTot` and `nTot - wCert = wTol`

- **Original Paper:** Dhananjoy Ghosh, Jaskaran Singh, [arXiv:2611.40868](https://arxiv.org/abs/2611.40868)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1b2b30609fc5fc9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sdi_selftest_q.py`](src/verify_sdi_selftest_q.py), [`lean/SdiSelftestQ.lean`](lean/SdiSelftestQ.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dhananjoy Ghosh, Jaskaran Singh ([arXiv:2611.40868](https://arxiv.org/abs/2611.40868), *Robust and parallel semi-device-independent self-testing of distinct quantum states*) study Robust and parallel semi-device-independent self-testing of distinct quantum states.

## Our Verified Contribution

1. **Universal Split Conservation proving certified faithful state score `wCert` and residual noise tolerance `1 <= wTol` summing to `wCert + wTol = wTot` satisfies `wCert < nTot` and `nTot - wCert = wTol` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Parallel Semi-Device-Independent Quantum Self-Testing Witness Partition) (Python `0/0/0`, `1b2b30609fc5fc9a`):** exact-Q/integer verification.
