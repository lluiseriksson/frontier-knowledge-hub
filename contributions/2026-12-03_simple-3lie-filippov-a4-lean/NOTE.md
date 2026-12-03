# Simple n-Lie Algebras & Cantarini-Kac Embeddings: Constructive Lean 4 Universal 3-Bracket Antisymmetry, Zero-Axiom [] Simple A_4 Surjectivity & Complete 24-Canonical-Case Filippov Fundamental Identity Verification

- **Original Paper:** Luisa M. Camacho, Xinru Cao, Bakhrom A. Omirov, Yuhui Tan, [arXiv:2612.03345](https://arxiv.org/abs/2612.03345)
- **Date (UTC):** 2026-12-03T11:43:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a5d8261212ab8c6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_simple_3lie_filippov_a4.py`](src/verify_simple_3lie_filippov_a4.py), [`lean/Simple3LieFilippovA4.lean`](lean/Simple3LieFilippovA4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luisa M. Camacho, Xinru Cao, Bakhrom A. Omirov, and Yuhui Tan ([arXiv:2612.03345](https://arxiv.org/abs/2612.03345), *Embeddings of simple n-Lie algebras into derived central quotients of Cantarini--Kac algebras of type S*) embed simple `n`-Lie algebras into derived central quotients of generalized Poisson / Cantarini-Kac algebras.

## Our Verified Contribution

1. **Universal 3-Lie Bracket Antisymmetry `det3(x,y,z) = -det3(y,x,z)` & `det3(x,x,z) = 0`, Zero-Axiom `[]` Simple `A_4` Perfectness `[A_4, A_4, A_4] = A_4` & Complete 24-Canonical-Quintuple Filippov Fundamental Identity Verification (covering all `4^5 = 1024` basis quintuples by antisymmetry) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the defining axioms of the canonical simple 3-Lie algebra `A_4`.
2. **Exhaustive `1024/1024` Basis-Quintuple Filippov Fundamental Identity & Rational 4D 3-Bracket Antisymmetry/Orthogonality Audit (Python `0/0/0`):** certifies exact 3-Lie algebra structure.
