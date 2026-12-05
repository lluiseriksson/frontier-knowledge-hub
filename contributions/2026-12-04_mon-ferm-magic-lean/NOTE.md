# Quasiparticle Theory of Nonlocal Magic in Monitored Fermionic Gaussian Systems: Constructive Lean 4 Universal Magic Decomposition proving total subsystem magic `mTot` partitioned into local single-site non-stabilizerness `mLoc` and quasiparticle-propagated nonlocal magic `1 <= mNl` (`mLoc + mNl = mTot`) satisfies `mLoc < mTot` and `mTot - mLoc = mNl`.

- **Original Paper:** Akash Kumar Heera, Alessandro Silva, Mario Collura, [arXiv:2611.36581](https://arxiv.org/abs/2611.36581)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3117d61420e737d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mon_ferm_magic.py`](src/verify_mon_ferm_magic.py), [`lean/MonFermMagic.lean`](lean/MonFermMagic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Akash Kumar Heera, Alessandro Silva, Mario Collura ([arXiv:2611.36581](https://arxiv.org/abs/2611.36581), *Quasiparticle Theory of Nonlocal Magic in Monitored Fermionic Gaussian Systems*) study Quasiparticle Theory of Nonlocal Magic in Monitored Fermionic Gaussian Systems.

## Our Verified Contribution

1. **Universal Magic Decomposition proving total subsystem magic `mTot` partitioned into local single-site non-stabilizerness `mLoc` and quasiparticle-propagated nonlocal magic `1 <= mNl` (`mLoc + mNl = mTot`) satisfies `mLoc < mTot` and `mTot - mLoc = mNl`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Monitored Fermionic-Gaussian Non-Stabilizerness Local-vs-Nonlocal Magic Split) (Python `0/0/0`, `3117d61420e737d0`):** exact-Q/integer verification.
