# Left Resolvents & Fredholm Complements: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Left-Inverse Range-Projection Idempotency ((T*L)^2 = T*L), Left-Invertibility Composition Closure & Left-Inverse Injectivity

- **Original Paper:** Yaashaa Golovanov, [arXiv:2612.01406](https://arxiv.org/abs/2612.01406)
- **Date (UTC):** 2026-12-03T15:43:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a8c72f6066ee594e`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_left_resolvent_fredholm.py`](src/verify_left_resolvent_fredholm.py), [`lean/LeftResolventFredholm.lean`](lean/LeftResolventFredholm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaashaa Golovanov ([arXiv:2612.01406](https://arxiv.org/abs/2612.01406), *Left resolvents, spectral-radius attainment, and Fredholm complements*) settles questions of Apostol--Clancey and Mbekhta on left resolvents, spectral-radius attainment of left inverses, and Fredholm range complements.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Left-Inverse Range-Projection Idempotency (`L*T = 1 -> (T*L)^2 = T*L`), Left-Invertibility Composition Closure (`(L2*L1)*(T1*T2) = 1`) & Left-Inverse Injectivity (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core left-resolvent projection algebra with zero axioms.
2. **Exact-Q Unilateral Right-Shift Left-Inverse & Range-Projection Audit (Python `0/0/0`):** checks `L o S = id` and `(S o L)^2 = S o L`.
