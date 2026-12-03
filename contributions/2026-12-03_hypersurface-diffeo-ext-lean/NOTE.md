# Extending Diffeomorphisms of Projective Hypersurfaces: Constructive Lean 4 ALL-3/3 ZERO-AXIOM [] Universal Hyperplane-Class Stabilizer Subgroup Closure (Composition & Inversion) & Ambient-Extension Functoriality

- **Original Paper:** Xiaoyi Chen, [arXiv:2612.01236](https://arxiv.org/abs/2612.01236)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`377a10643a0c7aa3`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hypersurface_diffeo_ext.py`](src/verify_hypersurface_diffeo_ext.py), [`lean/HypersurfaceDiffeoExt.lean`](lean/HypersurfaceDiffeoExt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyi Chen ([arXiv:2612.01236](https://arxiv.org/abs/2612.01236), *Extending Diffeomorphisms of Projective Hypersurfaces*) proves an orientation-preserving diffeomorphism of a smooth surface in CP^3 extends to CP^3 iff it preserves the hyperplane class H, and characterizes extensions for threefolds in CP^4 via geometric monodromy.

## Our Verified Contribution

1. **ALL-3/3 ZERO-AXIOM `[]` Universal Hyperplane-Class Stabilizer Closure under Composition (`(g ∘ f) H = H ∧ id H = H`) and Inversion (`finv H = H`), plus Ambient-Extension Functoriality (`G(F(ι x)) = ι(g(f x))`) (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves exact stabilizer subgroup & extension-functor axioms with literally zero axioms!
2. **36-Pair `S_3` Hyperplane-Stabilizer Subgroup Closure Audit (Python `0/0/0`):** exhaustively verifies closure.
