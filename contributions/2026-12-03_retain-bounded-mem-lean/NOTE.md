# RETAIN: Online Visual Query Localisation with Bounded Object-Level Memory: Constructive Lean 4 Universal bounded-memory stream invariant proving capacity-capped object memory (`min(sz + 1, cap)`) remains `<= cap` after any arbitrary number of incoming video frames `t`

- **Original Paper:** Sparsh Rastogi, Toan Nguyen, Chinmaya Panigrahy, Jatin Bedi, Flora D. Salim, [arXiv:2612.00920](https://arxiv.org/abs/2612.00920)
- **Date (UTC):** 2026-12-04T02:34:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2dafc485b55e1e56`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_retain_bounded_mem.py`](src/verify_retain_bounded_mem.py), [`lean/RetainBoundedMem.lean`](lean/RetainBoundedMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sparsh Rastogi, Toan Nguyen, Chinmaya Panigrahy, Jatin Bedi, Flora D. Salim ([arXiv:2612.00920](https://arxiv.org/abs/2612.00920), *RETAIN: Online Visual Query Localisation with Bounded Object-Level Memory*) study RETAIN: Online Visual Query Localisation with Bounded Object-Level Memory.

## Our Verified Contribution

1. **Universal bounded-memory stream invariant proving capacity-capped object memory (`min(sz + 1, cap)`) remains `<= cap` after any arbitrary number of incoming video frames `t` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RETAIN Bounded Object-Level Egocentric Video Memory Invariant) (Python `0/0/0`, `2dafc485b55e1e56`):** exact-Q/integer verification.
