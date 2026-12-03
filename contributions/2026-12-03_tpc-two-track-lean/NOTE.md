# High two-track resolution TPC concept: the Long-Target Tracker of the NA61/SHINE experiment at CERN: Constructive Lean 4 Universal TPC two-track linear-drift separation theorem (`x(t) = vd * t`, `vd > 0`, `t1 < t2`)

- **Original Paper:** Richard Laszlo Nagy, Kyle Keefer Allison, Gergo Hamar, Andras Laszlo, Alysia Diane Marino, Yoshikazu Nagai, [arXiv:2612.01896](https://arxiv.org/abs/2612.01896)
- **Date (UTC):** 2026-12-03T22:41:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ddf212c11e00612c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tpc_two_track.py`](src/verify_tpc_two_track.py), [`lean/TpcTwoTrack.lean`](lean/TpcTwoTrack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Richard Laszlo Nagy, Kyle Keefer Allison, Gergo Hamar, Andras Laszlo, Alysia Diane Marino, Yoshikazu Nagai ([arXiv:2612.01896](https://arxiv.org/abs/2612.01896), *High two-track resolution TPC concept: the Long-Target Tracker of the NA61/SHINE experiment at CERN*) study High two-track resolution TPC concept: the Long-Target Tracker of the NA61/SHINE experiment at CERN.

## Our Verified Contribution

1. **Universal TPC two-track linear-drift separation theorem (`x(t) = vd * t`, `vd > 0`, `t1 < t2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NA61/SHINE Long-Target Tracker TPC: Two-Track Drift Separation Theorem) (Python `0/0/0`, `ddf212c11e00612c`):** exact-Q/integer verification.
