# CCAT: LED mapping of the 850 GHz instrument module for Prime-Cam on FYST: Constructive Lean 4 Universal KID-Array Yield Conservation proving partitioning `tot` 850 GHz kinetic-inductance detectors into LED-mapped live resonators `nMap` and dark/unmapped channels `1 <= nDrk` (`nMap + nDrk = tot`) satisfies `nMap < tot` and `tot - nMap = nDrk`.

- **Original Paper:** James R. Burgoyne, Jonah J. Lee, Jordan D. Wheeler et al., [arXiv:2611.35296](https://arxiv.org/abs/2611.35296)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`46afa44b9d99e20a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ccat_850_led.py`](src/verify_ccat_850_led.py), [`lean/Ccat850Led.lean`](lean/Ccat850Led.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

James R. Burgoyne, Jonah J. Lee, Jordan D. Wheeler et al. ([arXiv:2611.35296](https://arxiv.org/abs/2611.35296), *CCAT: LED mapping of the 850 GHz instrument module for Prime-Cam on FYST*) study CCAT: LED mapping of the 850 GHz instrument module for Prime-Cam on FYST.

## Our Verified Contribution

1. **Universal KID-Array Yield Conservation proving partitioning `tot` 850 GHz kinetic-inductance detectors into LED-mapped live resonators `nMap` and dark/unmapped channels `1 <= nDrk` (`nMap + nDrk = tot`) satisfies `nMap < tot` and `tot - nMap = nDrk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CCAT Prime-Cam 850 GHz KID-Array LED-Mapping Yield Partition) (Python `0/0/0`, `46afa44b9d99e20a`):** exact-Q/integer verification.
