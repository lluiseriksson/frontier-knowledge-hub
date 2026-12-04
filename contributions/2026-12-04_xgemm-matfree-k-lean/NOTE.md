# xgemm: Matrix-Free Gaussian and Time-Delay Kernel Operations: Constructive Lean 4 Universal Matrix-Free Memory Dominance proving for any problem size `n >= 2`, linear vector storage `n` strictly dominates materialized dense Gram matrix `n * n` (`n < n * n`)

- **Original Paper:** Julio Candanedo, [arXiv:2612.00062](https://arxiv.org/abs/2612.00062)
- **Date (UTC):** 2026-12-04T12:06:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8985d1ff4d64ca2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xgemm_matfree_k.py`](src/verify_xgemm_matfree_k.py), [`lean/XgemmMatfreeK.lean`](lean/XgemmMatfreeK.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julio Candanedo ([arXiv:2612.00062](https://arxiv.org/abs/2612.00062), *xgemm: Matrix-Free Gaussian and Time-Delay Kernel Operations*) study xgemm: Matrix-Free Gaussian and Time-Delay Kernel Operations.

## Our Verified Contribution

1. **Universal Matrix-Free Memory Dominance proving for any problem size `n >= 2`, linear vector storage `n` strictly dominates materialized dense Gram matrix `n * n` (`n < n * n`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (xgemm Matrix-Free Kernel Linear-vs-Quadratic Memory Dominance) (Python `0/0/0`, `b8985d1ff4d64ca2`):** exact-Q/integer verification.
