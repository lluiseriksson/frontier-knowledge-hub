# A statistical framework for the modelling of synchrotron emission: Constructive Lean 4 Universal Synchrotron Moment Expansion proving total foreground intensity budget `tot = base + corr` combining mean power-law emission `base` and spectral-index dispersion moments `1 <= corr` satisfies `base < tot` and `tot - base = corr`.

- **Original Paper:** Zheng Zhang, Jens Chluba, Robert Watson, [arXiv:2611.41134](https://arxiv.org/abs/2611.41134)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`16b2af3350cef61e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_synch_stat_mod.py`](src/verify_synch_stat_mod.py), [`lean/SynchStatMod.lean`](lean/SynchStatMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zheng Zhang, Jens Chluba, Robert Watson ([arXiv:2611.41134](https://arxiv.org/abs/2611.41134), *A statistical framework for the modelling of synchrotron emission*) study A statistical framework for the modelling of synchrotron emission.

## Our Verified Contribution

1. **Universal Synchrotron Moment Expansion proving total foreground intensity budget `tot = base + corr` combining mean power-law emission `base` and spectral-index dispersion moments `1 <= corr` satisfies `base < tot` and `tot - base = corr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Statistical Synchrotron Foreground Mean-Plus-Moment-Correction Budget) (Python `0/0/0`, `16b2af3350cef61e`):** exact-Q/integer verification.
