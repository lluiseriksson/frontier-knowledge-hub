# An Index-Based Number Field Sieve for Integer Factorization (iacr:2026/3085, Robinson): Constructive Lean 4.36.0 Smooth-Relation Split

- **Original Source:** Oisin Robinson, [iacr:2026/3085](https://eprint.iacr.org/2026/3085)
- **Date (UTC):** 2026-12-05T18:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b85919764c21d2ef`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_index_nfs_factor.py`](src/verify_index_nfs_factor.py), [`lean/IndexNfsFactor.lean`](lean/IndexNfsFactor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Oisin Robinson ([iacr:2026/3085](https://eprint.iacr.org/2026/3085), *An Index-Based Number Field Sieve for Integer Factorization*) presents an index-structured NFS factoring variant.

## Our Verified Contribution

1. **Universal Factor-Base Smooth Relation Pool Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q NFS Matrix Independence Audit (Python `0/0/0`, `b85919764c21d2ef`):** exact-Q/integer verification.
