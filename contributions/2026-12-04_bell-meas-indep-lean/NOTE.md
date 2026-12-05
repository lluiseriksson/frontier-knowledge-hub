# Determinism, superdeterminism, and measurement independence in Bell-type setups: Constructive Lean 4 Universal Bell-Correlation Hierarchy proving strictly ordered correlation bounds `sLHV < sQ < sNS` satisfy `sLHV < sNS` and exact additive excess `(sQ - sLHV) + (sNS - sQ) = sNS - sLHV` (quantized `200 < 282 < 400` for `2 < 2*sqrt(2) < 4`).

- **Original Paper:** Francesco Giacosa, [arXiv:2612.04518](https://arxiv.org/abs/2612.04518)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d2e2f100f6ae250`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bell_meas_indep.py`](src/verify_bell_meas_indep.py), [`lean/BellMeasIndep.lean`](lean/BellMeasIndep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Giacosa ([arXiv:2612.04518](https://arxiv.org/abs/2612.04518), *Determinism, superdeterminism, and measurement independence in Bell-type setups*) study Determinism, superdeterminism, and measurement independence in Bell-type setups.

## Our Verified Contribution

1. **Universal Bell-Correlation Hierarchy proving strictly ordered correlation bounds `sLHV < sQ < sNS` satisfy `sLHV < sNS` and exact additive excess `(sQ - sLHV) + (sNS - sQ) = sNS - sLHV` (quantized `200 < 282 < 400` for `2 < 2*sqrt(2) < 4`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CHSH Bell-Hierarchy Local-Hidden-Variable vs Quantum vs No-Signaling Bracket) (Python `0/0/0`, `4d2e2f100f6ae250`):** exact-Q/integer verification.
