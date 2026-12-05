# Toccata: Scaling Dexterous Hand-Object Tracking with Physics Simulation Gradients: Constructive Lean 4 Universal 5-Finger Contact-Capacity Envelope proving bounding each digit's contact points (`f1..f5 <= cMax`) guarantees aggregate hand-object contacts satisfy `f1 + f2 + f3 + f4 + f5 <= 5 * cMax`

- **Original Paper:** Tianhao Zang, Pengfei Zhou, Hanyu Zhou, Haidong Huang, Shixuan Chen, Wei Zhang, [arXiv:2612.06199](https://arxiv.org/abs/2612.06199)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`597fcd6e60cf5ee8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_toccata_hand_tr.py`](src/verify_toccata_hand_tr.py), [`lean/ToccataHandTr.lean`](lean/ToccataHandTr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianhao Zang, Pengfei Zhou, Hanyu Zhou, Haidong Huang, Shixuan Chen, Wei Zhang ([arXiv:2612.06199](https://arxiv.org/abs/2612.06199), *Toccata: Scaling Dexterous Hand-Object Tracking with Physics Simulation Gradients*) study Toccata: Scaling Dexterous Hand-Object Tracking with Physics Simulation Gradients.

## Our Verified Contribution

1. **Universal 5-Finger Contact-Capacity Envelope proving bounding each digit's contact points (`f1..f5 <= cMax`) guarantees aggregate hand-object contacts satisfy `f1 + f2 + f3 + f4 + f5 <= 5 * cMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Toccata 5-Finger Dexterous Hand-Object Contact-Wrench Budget Bound) (Python `0/0/0`, `597fcd6e60cf5ee8`):** exact-Q/integer verification.
