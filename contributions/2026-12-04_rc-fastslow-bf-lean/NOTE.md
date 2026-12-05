# Reservoir computing with fast-slow separation for robustly reconstructing bifurcations: Constructive Lean 4 Universal Two-Timescale Reservoir Partition proving `1 <= nFast` fast-decaying and `1 <= nSlow` slow-memory reservoir nodes strictly expand total recurrent state dimension `nFast < nFast + nSlow ∧ nSlow < nFast + nSlow` with exact recovery `(nFast + nSlow) - nFast = nSlow`.

- **Original Paper:** Satoshi Oishi, Hideyuki Suzuki, Sho Shirasaka, [arXiv:2612.05640](https://arxiv.org/abs/2612.05640)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`734bcb18c5799c4d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rc_fastslow_bf.py`](src/verify_rc_fastslow_bf.py), [`lean/RcFastslowBf.lean`](lean/RcFastslowBf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Satoshi Oishi, Hideyuki Suzuki, Sho Shirasaka ([arXiv:2612.05640](https://arxiv.org/abs/2612.05640), *Reservoir computing with fast-slow separation for robustly reconstructing bifurcations*) study Reservoir computing with fast-slow separation for robustly reconstructing bifurcations.

## Our Verified Contribution

1. **Universal Two-Timescale Reservoir Partition proving `1 <= nFast` fast-decaying and `1 <= nSlow` slow-memory reservoir nodes strictly expand total recurrent state dimension `nFast < nFast + nSlow ∧ nSlow < nFast + nSlow` with exact recovery `(nFast + nSlow) - nFast = nSlow`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fast-Slow Separated Reservoir Computing Sub-Population Partition) (Python `0/0/0`, `734bcb18c5799c4d`):** exact-Q/integer verification.
