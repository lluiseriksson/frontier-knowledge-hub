# Symmetric Adjoint Distributors & Cauchy-Bilateral Quantaloids: 100% Zero-Axiom Lean 4 Proofs of Lemma L-10 Bimodule Adjunction Equivalence & Symmetric Adjoint Closure

- **Original Paper:** Isar Stubbe, [arXiv:2612.01402](https://arxiv.org/abs/2612.01402)
- **Date (UTC):** 2026-12-03T00:52:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0430405bda6525cc`), Lean 4.36.0 `3/3` (**3/3 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_symmetric_adjoint_quantaloids.py`](src/verify_symmetric_adjoint_quantaloids.py), [`lean/SymmetricAdjointQuantaloids.lean`](lean/SymmetricAdjointQuantaloids.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Isar Stubbe ([arXiv:2612.01402](https://arxiv.org/abs/2612.01402), *On symmetric adjoint distributors, Cauchy-bilateral quantaloids, and a distributive law*) proves `Lemma L-10` (a bimodule `f : (A, m) -|-> (B, n)` has a right adjoint in `Mod(Q)` iff `f : (A, 1_A) -|-> (B, n)` does, with the exact same underlying right adjoint `g`) and characterizes symmetric adjoints (`f -| f^o`) in involutive quantaloids (`Lemma L0`/`Theorem P1`).

## Our Verified Contribution

1. **100% Zero-Axiom (`3/3 []`) Locally-Ordered Quantaloid & Involutive Symmetric-Adjoint Proofs (Lean 4):** Over ANY poset-enriched category / quantaloid, proves BOTH directions of `Lemma L-10` (showing `m o g = g` follows automatically from `g = 1_A o g <= m o g <= g o f o m o g = g o f o g <= g o n = g`), AND over ANY involutive quantaloid proves that identities are symmetric adjoints and symmetric adjoints are closed under composition — all three theorems with **ZERO axioms (`[]`)**!
2. **Exact `Rel_3` Quantaloid Audit (Python `0/0/0`):** Enumerates all `512` relations on `{0, 1, 2}`, finding all `29` monads (preorders), all `27` symmetric adjoints (matching exact partial/total bijective/surjective characterization), and auditing `Lemma L-10` on all `354` bimodules with `0` discrepancies.
