# From A to B: Amplitudes for Bound Observables: Constructive Lean 4 Universal Amplitude-to-Bound Spectral Split proving continued on-shell observable `oTot` decomposed into radiative cut contribution `oRad` and bound-pole contribution `1 <= oBnd` (`oRad + oBnd = oTot`) satisfies `oRad < oTot` and `oTot - oRad = oBnd`.

- **Original Paper:** Majed Khalaf, David A. Kosower, Donal O'Connell et al., [arXiv:2611.37852](https://arxiv.org/abs/2611.37852)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b525f0b9d598a7bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_amp_bound_obs.py`](src/verify_amp_bound_obs.py), [`lean/AmpBoundObs.lean`](lean/AmpBoundObs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Majed Khalaf, David A. Kosower, Donal O'Connell et al. ([arXiv:2611.37852](https://arxiv.org/abs/2611.37852), *From A to B: Amplitudes for Bound Observables*) study From A to B: Amplitudes for Bound Observables.

## Our Verified Contribution

1. **Universal Amplitude-to-Bound Spectral Split proving continued on-shell observable `oTot` decomposed into radiative cut contribution `oRad` and bound-pole contribution `1 <= oBnd` (`oRad + oBnd = oTot`) satisfies `oRad < oTot` and `oTot - oRad = oBnd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KMOC-Style Bound-Observable Continuation Asymptotic vs Bound-State Spectral Partition) (Python `0/0/0`, `b525f0b9d598a7bc`):** exact-Q/integer verification.
