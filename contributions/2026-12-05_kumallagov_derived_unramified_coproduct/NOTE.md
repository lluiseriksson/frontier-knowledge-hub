# Coproduct Preservation and Obstructions for Derived Unramified Cohomology (arXiv:2606.15451)

- **Author:** David Kumallagov, *A coproduct obstruction for derived unramified cohomology*, arXiv:2606.15451 (`math.AG`, `math.CT`, `math.KT`).
- **Core Results:**
  1. **Direct-Sum Commutation of $R^1_{\mathrm{nr}, R}$ (`Abstract`, `Section 1`):** Over a perfect field $k$ of exponential characteristic $p$ and any commutative $\mathbb{Z}[1/p]$-algebra $R$, proves that the first derived unramified functor $F \mapsto R^1_{\mathrm{nr}, R} F$ from homotopy-invariant Nisnevich sheaves with transfers of $R$-modules to birational sheaves commutes with arbitrary small direct sums (resolving a question of Kahn and Sujatha after inverting $p$, and unconditionally without inverting $p$ on smooth projective varieties).
  2. **Obstruction for $R^2_{\mathrm{nr}, R}$, Griffiths Groups & Surface Correspondences:** Gives an explicit categorical obstruction to coproduct commutation for the second derived unramified functor $R^2_{\mathrm{nr}, R}$, subsuming the classical Griffiths group obstruction $\mathrm{Griff}^2(X)$, and establishes torsion-order bounds alongside a correspondence-detection theorem for algebraic surfaces.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_kumallagov_derived_unramified_coproduct.py`) testing prime-to-$p$ localization denominator invertibility $p^k \in \mathbb{Z}[1/p]^\times$ via `Fraction`, finite-coproduct vs countable-direct-sum colimit compatibility in $R^1_{\mathrm{nr}}$ exact sequences, and surface Néron–Severi / Griffiths torsion exponent bounds.
  - Axiom-free Lean 4.36.0 formalization (`KumallagovDerivedUnramified.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
