# A Radial-Velocity Error in NOVAS Stellar Epoch Propagation: Constructive Lean 4 Universal astrometric bias-cancellation identity proving applying exact signed correction `vTrue - vBug` to erroneous epoch-propagated velocity `vBug` recovers `vTrue` identically (`vBug + (vTrue - vBug) = vTrue`) on `Int`

- **Original Paper:** Mike Kretlow, [arXiv:2612.00035](https://arxiv.org/abs/2612.00035)
- **Date (UTC):** 2026-12-04T07:17:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b477ee54c0e3292a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_novas_rv_epoch.py`](src/verify_novas_rv_epoch.py), [`lean/NovasRvEpoch.lean`](lean/NovasRvEpoch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mike Kretlow ([arXiv:2612.00035](https://arxiv.org/abs/2612.00035), *A Radial-Velocity Error in NOVAS Stellar Epoch Propagation*) study A Radial-Velocity Error in NOVAS Stellar Epoch Propagation.

## Our Verified Contribution

1. **Universal astrometric bias-cancellation identity proving applying exact signed correction `vTrue - vBug` to erroneous epoch-propagated velocity `vBug` recovers `vTrue` identically (`vBug + (vTrue - vBug) = vTrue`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NOVAS Stellar Epoch-Propagation Radial-Velocity Bias-Correction Identity) (Python `0/0/0`, `b477ee54c0e3292a`):** exact-Q/integer verification.
