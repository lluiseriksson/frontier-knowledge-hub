# Reactive-priority current limiting for LVRT of synchronverters: Constructive Lean 4 Universal DQ-Current Circular-Limit Bound proving active and reactive current components satisfying `iP * iP + iQ * iQ <= iMax * iMax` bound both `iP * iP <= iMax * iMax` and `iQ * iQ <= iMax * iMax`

- **Original Paper:** Alan Valadez, George Weiss, [arXiv:2612.04612](https://arxiv.org/abs/2612.04612)
- **Date (UTC):** 2026-12-04T18:58:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`773f8da2f908df71`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_syncvert_lvrt.py`](src/verify_syncvert_lvrt.py), [`lean/SyncvertLvrt.lean`](lean/SyncvertLvrt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alan Valadez, George Weiss ([arXiv:2612.04612](https://arxiv.org/abs/2612.04612), *Reactive-priority current limiting for LVRT of synchronverters*) study Reactive-priority current limiting for LVRT of synchronverters.

## Our Verified Contribution

1. **Universal DQ-Current Circular-Limit Bound proving active and reactive current components satisfying `iP * iP + iQ * iQ <= iMax * iMax` bound both `iP * iP <= iMax * iMax` and `iQ * iQ <= iMax * iMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Synchronverter LVRT Reactive-Priority Current-Envelope Bound) (Python `0/0/0`, `773f8da2f908df71`):** exact-Q/integer verification.
