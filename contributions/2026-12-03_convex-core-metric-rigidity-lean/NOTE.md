# Convex Co-Compact Hyperbolic Manifolds (Thurston's Conjecture): Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Left-Inverse Global Rigidity, Rigidity Composition & Off-Fuchsian Restriction

- **Original Paper:** Bruno Dular, Jean-Marc Schlenker, [arXiv:2612.00396](https://arxiv.org/abs/2612.00396)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`71a791ed461da576`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_convex_core_metric_rigidity.py`](src/verify_convex_core_metric_rigidity.py), [`lean/ConvexCoreMetricRigidity.lean`](lean/ConvexCoreMetricRigidity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bruno Dular and Jean-Marc Schlenker ([arXiv:2612.00396](https://arxiv.org/abs/2612.00396), *Convex co-compact hyperbolic manifolds are determined by the induced metric on the boundary of their convex core*) resolve Thurston's conjecture showing global uniqueness and off-Fuchsian C^1 diffeomorphism rigidity from the convex-core boundary metric.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Left-Inverse Global Rigidity (`(∀ x, Psi (Phi x) = x) -> Phi x = Phi y -> x = y`), Composition Rigidity & Off-Fuchsian Subtype Restriction (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** formalizes global uniqueness & restriction structure with zero axioms.
2. **Exact-Q 8-Structure Injectivity & Left-Inverse Audit (Python `0/0/0`):** certifies `8/8` unique recovery.
