# Codimension-4 Nilpotent Orbit Degenerations in Type A: Constructive Lean 4 Proofs of Conjugate-Square Moment Identity, Prefix-Balanced Row/Column Removal & Proposition codim4threecases Completeness

- **Original Paper:** Mengwei Hu, [arXiv:2612.02422](https://arxiv.org/abs/2612.02422)
- **Date (UTC):** 2026-12-03T01:47:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c24e3996014a8038`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_codim4_nilpotent_degenerations.py`](src/verify_codim4_nilpotent_degenerations.py), [`lean/Codim4NilpotentDegenerations.lean`](lean/Codim4NilpotentDegenerations.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengwei Hu ([arXiv:2612.02422](https://arxiv.org/abs/2612.02422), *Codimension-4 singularities in nilpotent orbit closures and the symmetric pair `(gl_{p+q}, gl_p + gl_q)`*) proves `Proposition codim4threecases` (`introthreecases`): up to simultaneous row and column removal, every codimension-4 nilpotent degeneration `lambda > mu` in type A falls into one of three explicit families: `(n) > (n-2,2)`, `(m,n) > (m-1,n,1)`, and `(m,n,k) > (m-1,n+1,k-1,1)`.

## Our Verified Contribution

1. **Constructive Moment Identity, General Prefix-Balanced Row/Column Removal & Completeness Cert (Lean 4):** Proves `sum_j (lambda'_j)^2 = sum_{i>=0} (2i+1) lambda_i` for ALL partitions `lambda`, proves exact invariance of orbit codimension under general prefix-balanced row removal (`l1 ++ [r] ++ l2` with equal prefix length & suffix size, unifying top, bottom, and middle row removal in Case 3!) and initial column removal, proves exact `codim = 4` universally for ALL THREE infinite families of `Proposition codim4threecases`, AND certifies 100% completeness across ALL dominance pairs for `1 <= n <= 8` in Lean's kernel!
2. **30,287-Pair Exhaustive Completeness Audit (`n = 1..15`, Python `0/0/0`):** Audits all `683` partitions and all `30,287` strict dominance pairs up to `n = 15`, certifying `854/854` codimension-4 pairs reduce to Hu's 3 families (`247` Family 1, `525` Family 2, `82` Family 3, `0` exceptions) plus `862` parametric checks.
