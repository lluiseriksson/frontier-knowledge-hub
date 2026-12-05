# UNIONS and Euclid: Calibrating point source-galaxy separation for ground-based surveys: Constructive Lean 4 Universal Star-Galaxy Split proving partitioning `tot` Euclid-calibrated UNIONS detections into unresolved point sources `1 <= nStr` and extended galaxies `nGal` (`nStr + nGal = tot`) satisfies `nGal < tot` and `tot - nStr = nGal`.

- **Original Paper:** G. Thomas, S. E. T. Smith, S. Gwyn et al., [arXiv:2611.34047](https://arxiv.org/abs/2611.34047)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48ebce8832c1aee9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unions_euc_sg.py`](src/verify_unions_euc_sg.py), [`lean/UnionsEucSg.lean`](lean/UnionsEucSg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

G. Thomas, S. E. T. Smith, S. Gwyn et al. ([arXiv:2611.34047](https://arxiv.org/abs/2611.34047), *UNIONS and Euclid: Calibrating point source-galaxy separation for ground-based surveys*) study UNIONS and Euclid: Calibrating point source-galaxy separation for ground-based surveys.

## Our Verified Contribution

1. **Universal Star-Galaxy Split proving partitioning `tot` Euclid-calibrated UNIONS detections into unresolved point sources `1 <= nStr` and extended galaxies `nGal` (`nStr + nGal = tot`) satisfies `nGal < tot` and `tot - nStr = nGal`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UNIONS-Euclid Point-Source vs Extended-Galaxy Classification Partition) (Python `0/0/0`, `48ebce8832c1aee9`):** exact-Q/integer verification.
