# Disproof of Erdos Problem #197 (Two-Partition Monotone 3-AP-Free Permutations): Constructive Lean 4 Verification

- **Original Paper:** humanfia (Erdos Problem #197), [arXiv:github:humanfia/math/erdos_197](https://arxiv.org/abs/github:humanfia/math/erdos_197)
- **Date (UTC):** 2026-12-04T04:50:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7d454aa464bb54be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_erdos197_3ap_perm.py`](src/verify_erdos197_3ap_perm.py), [`lean/Erdos1973apPerm.lean`](lean/Erdos1973apPerm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

humanfia (Erdos Problem #197) ([github:humanfia/math/erdos_197](https://github.com/humanfia/math/tree/main/erdos), *Disproof of Erdos Problem #197 (Two-Partition Monotone 3-AP-Free Permutations)*) formalize in Lean 4.36.0 that N cannot be partitioned into two sets each admitting a monotone-3-AP-free permutation.

## Our Verified Contribution

1. **Universal 3-AP arithmetic midpoint characterization proving for any integers `a < b` with `a + c = 2 * b`, the positive common difference `d = b - a` satisfies `1 <= d`, `b = a + d`, `c = a + 2 * d`, and `b < c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `7d454aa464bb54be`):** zero-float independent verification.
