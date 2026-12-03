# Catalytic P Systems with One Catalyst Are Computationally Complete: Constructive Lean 4 Universal All-Step Catalyst Conservation, Exact Addition Register-Machine Correctness & Zero-Axiom [] Trace Kernel

- **Original Paper:** Petr Sosik, [arXiv:2612.04280](https://arxiv.org/abs/2612.04280)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f00b3fabbcd55a61`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_catalytic_p_system_one_catalyst.py`](src/verify_catalytic_p_system_one_catalyst.py), [`lean/CatalyticPSystemOneCatalyst.lean`](lean/CatalyticPSystemOneCatalyst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Petr Sosik ([arXiv:2612.04280](https://arxiv.org/abs/2612.04280), *Catalytic P systems with one catalyst are computationally complete*) resolves the long-standing open problem in membrane computing, proving that a single membrane with one catalyst in maximally parallel mode generates every recursively enumerable set.

## Our Verified Contribution

1. **Universal All-Step 1-Catalyst Conservation, All-`(x, y)` Addition Correctness & Zero-Axiom `[]` Trace Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal invariant `(runAdd t cfg).cat = 1` for EVERY step count `t : Nat`; (b) universal register-machine correctness `runAdd (2*(x+y) + 2) ⟨1, 0, x, y, 0⟩ = ⟨1, 4, 0, 0, x + y⟩` for EVERY `x, y : Nat`; and (c) **ZERO-AXIOM `[]`** kernel trace verification on concrete 1-catalyst executions.
2. **Exact 1-Catalyst Multiset Register-Machine Simulation (Add, Double, Multiply) Audit (Python `0/0/0`):** Simulates addition (16 pairs), doubling (9 inputs), and nested-loop multiplication (16 pairs) while verifying `#c == 1` at every single step.
