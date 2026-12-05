# Benchmarking AIMIP models over the satellite era: Reproducing the training record does not imply physical consistency: Constructive Lean 4 Universal Satellite-Era Record Partition proving splitting `tot` satellite-era years into training years `tr` and physical-consistency evaluation years `1 <= ev` (`tr + ev = tot`) satisfies `tr < tot` and `tot - tr = ev`.

- **Original Paper:** Ian Baxter, Katharine Rucker, Bingrui Wu et al., [arXiv:2611.38495](https://arxiv.org/abs/2611.38495)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87f698c306c8d7c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aimip_sat_cons.py`](src/verify_aimip_sat_cons.py), [`lean/AimipSatCons.lean`](lean/AimipSatCons.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ian Baxter, Katharine Rucker, Bingrui Wu et al. ([arXiv:2611.38495](https://arxiv.org/abs/2611.38495), *Benchmarking AIMIP models over the satellite era: Reproducing the training record does not imply physical consistency*) study Benchmarking AIMIP models over the satellite era: Reproducing the training record does not imply physical consistency.

## Our Verified Contribution

1. **Universal Satellite-Era Record Partition proving splitting `tot` satellite-era years into training years `tr` and physical-consistency evaluation years `1 <= ev` (`tr + ev = tot`) satisfies `tr < tot` and `tot - tr = ev`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AIMIP Satellite-Era Training-vs-Physical-Consistency Holdout Partition) (Python `0/0/0`, `87f698c306c8d7c4`):** exact-Q/integer verification.
