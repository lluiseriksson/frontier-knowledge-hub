# Arrayset Revisited: Constructive Lean 4 Universal Bounded Arrayset Insertion Safety proving inserting a fresh element into an arrayset with `n < cap` preserves capacity `n + 1 <= cap` while strictly decrementing free slots `cap - (n + 1) < cap - n`

- **Original Paper:** David Hardin (Collins Aerospace), [arXiv:2612.05746](https://arxiv.org/abs/2612.05746)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d29bc3bae1fa089`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_arrayset_acl2.py`](src/verify_arrayset_acl2.py), [`lean/ArraysetAcl2.lean`](lean/ArraysetAcl2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Hardin (Collins Aerospace) ([arXiv:2612.05746](https://arxiv.org/abs/2612.05746), *Arrayset Revisited*) study Arrayset Revisited.

## Our Verified Contribution

1. **Universal Bounded Arrayset Insertion Safety proving inserting a fresh element into an arrayset with `n < cap` preserves capacity `n + 1 <= cap` while strictly decrementing free slots `cap - (n + 1) < cap - n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Arrayset Bounded-Capacity Insertion Slot Conservation) (Python `0/0/0`, `5d29bc3bae1fa089`):** exact-Q/integer verification.
