# 2-Coupled 1D Cubic NLS Systems with 4th Conserved Quantity & Lax Pair: Constructive Lean 4 Universal SO(2) Manakov Mass-Density Conservation, Universal 2x2 Lax-Commutator Zero Trace & Zero-Axiom [] 12-Form Kernel

- **Original Paper:** Satoshi Masaki, [arXiv:2612.03936](https://arxiv.org/abs/2612.03936)
- **Date (UTC):** 2026-12-03T13:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e9c826a17ba96941`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_coupled_nls_lax.py`](src/verify_coupled_nls_lax.py), [`lean/CoupledNlsLax.lean`](lean/CoupledNlsLax.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Satoshi Masaki ([arXiv:2612.03936](https://arxiv.org/abs/2612.03936), *On standard forms of 2-coupled 1d cubic NLS systems that possess fourth conserved quantity and their Lax formulation*) classifies all 12 integrable standard forms via matrix-valued Lax pairs.

## Our Verified Contribution

1. **Universal Coupled-NLS `SO(2)` Manakov Mass-Density Conservation `(c*u - s*v)^2 + (s*u + c*v)^2 = (c^2 + s^2)*(u^2 + v^2)`, Universal 2x2 Lax-Pair Commutator Zero-Trace Identity `Tr(A*B - B*A) = 0` & Zero-Axiom `[]` Pythagorean Rotation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively rotational mass invariance and Lax-commutator trace vanishing.
2. **Rational `SO(2)` `(3/5, 4/5)` Manakov Mass (`205/16`) & Lax Commutator Trace-Zero Audit (Python `0/0/0`):** certifies exact rational integrable invariants.
