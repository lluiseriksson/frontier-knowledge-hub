# Investigating encounters between black holes in gravitational NBODY simulations of globular clusters using BH-VR: Constructive Lean 4 Universal N-Body BH-Encounter Partition proving partitioning `tot` close black-hole encounters into unbound hyperbolic flybys `fly` and bound binary/GW captures `1 <= cap` (`fly + cap = tot`) yields `fly < tot` and `tot - fly = cap`.

- **Original Paper:** Gaku Kawashima, Lucy O. McNeill, Shiu-Hang Lee, [arXiv:2611.37586](https://arxiv.org/abs/2611.37586)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aaaf4ee1ad9e6d24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bhvr_gc_enc.py`](src/verify_bhvr_gc_enc.py), [`lean/BhvrGcEnc.lean`](lean/BhvrGcEnc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gaku Kawashima, Lucy O. McNeill, Shiu-Hang Lee ([arXiv:2611.37586](https://arxiv.org/abs/2611.37586), *Investigating encounters between black holes in gravitational NBODY simulations of globular clusters using BH-VR*) study Investigating encounters between black holes in gravitational NBODY simulations of globular clusters using BH-VR.

## Our Verified Contribution

1. **Universal N-Body BH-Encounter Partition proving partitioning `tot` close black-hole encounters into unbound hyperbolic flybys `fly` and bound binary/GW captures `1 <= cap` (`fly + cap = tot`) yields `fly < tot` and `tot - fly = cap`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BH-VR Globular-Cluster Black-Hole Encounter Flyby-vs-Capture Conservation) (Python `0/0/0`, `aaaf4ee1ad9e6d24`):** exact-Q/integer verification.
