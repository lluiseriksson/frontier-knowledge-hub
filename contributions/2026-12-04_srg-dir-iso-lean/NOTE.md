# On isomorphism testing of strongly regular direction graphs: Constructive Lean 4 Universal SRG Non-Neighbor Partition Conservation proving vertex count `n = 1 + k + nNon` with `1 <= nNon` guarantees `k + 1 < n ∧ n - k - 1 = nNon`

- **Original Paper:** Mikhael Muzychuk, Ilia Ponomarenko, Chi Hoi Yip, [arXiv:2612.04430](https://arxiv.org/abs/2612.04430)
- **Date (UTC):** 2026-12-04T18:58:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3a35f5cbcd4f4f50`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_srg_dir_iso.py`](src/verify_srg_dir_iso.py), [`lean/SrgDirIso.lean`](lean/SrgDirIso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mikhael Muzychuk, Ilia Ponomarenko, Chi Hoi Yip ([arXiv:2612.04430](https://arxiv.org/abs/2612.04430), *On isomorphism testing of strongly regular direction graphs*) study On isomorphism testing of strongly regular direction graphs.

## Our Verified Contribution

1. **Universal SRG Non-Neighbor Partition Conservation proving vertex count `n = 1 + k + nNon` with `1 <= nNon` guarantees `k + 1 < n ∧ n - k - 1 = nNon` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strongly Regular Graph Two-Path Counting Parameter Identity) (Python `0/0/0`, `3a35f5cbcd4f4f50`):** exact-Q/integer verification.
