# What Parameter and Boundary-Operator Revisions Cost a Physics-Informed Surrogate: Break-Even Reuse in Composite Cure-Cycle Optimization: Constructive Lean 4 Universal break-even amortization equivalence proving across `K` cure-cycle solves with per-solve FEM cost `cFem >= cInf`, surrogate reuse beats pure FEM (`cTrain + cRev + K * cInf <= K * cFem`) IFF fixed training-plus-revision overhead `cTrain + cRev` fits inside per-solve savings `K * (cFem - cInf)`

- **Original Paper:** Joshua Gibson, Andrew Couch, Cheng Chen, [arXiv:2612.03173](https://arxiv.org/abs/2612.03173)
- **Date (UTC):** 2026-12-04T04:51:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf77dc75a9707c21`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pinn_cure_break.py`](src/verify_pinn_cure_break.py), [`lean/PinnCureBreak.lean`](lean/PinnCureBreak.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joshua Gibson, Andrew Couch, Cheng Chen ([arXiv:2612.03173](https://arxiv.org/abs/2612.03173), *What Parameter and Boundary-Operator Revisions Cost a Physics-Informed Surrogate: Break-Even Reuse in Composite Cure-Cycle Optimization*) study What Parameter and Boundary-Operator Revisions Cost a Physics-Informed Surrogate: Break-Even Reuse in Composite Cure-Cycle Optimization.

## Our Verified Contribution

1. **Universal break-even amortization equivalence proving across `K` cure-cycle solves with per-solve FEM cost `cFem >= cInf`, surrogate reuse beats pure FEM (`cTrain + cRev + K * cInf <= K * cFem`) IFF fixed training-plus-revision overhead `cTrain + cRev` fits inside per-solve savings `K * (cFem - cInf)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Composite Cure-Cycle Surrogate Break-Even Reuse Conservation) (Python `0/0/0`, `cf77dc75a9707c21`):** exact-Q/integer verification.
