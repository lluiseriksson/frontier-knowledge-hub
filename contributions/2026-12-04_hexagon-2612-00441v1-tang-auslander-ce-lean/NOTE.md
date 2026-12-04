# Counterexamples to Auslander & Bielefeld Representation-Dimension Bounds (hexagon:2612.00441v1, Tang): Constructive Lean 4.36.0 Refutation Gap & Kernel

- **Original Source:** Qiyue Tang, [hexagon:2612.00441v1](https://hexagonmath.org/2612.00441v1)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`37fee8d96b246cfc`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_tang_repdim_ce.py`](src/verify_tang_repdim_ce.py), [`lean/TangRepdimCe.lean`](lean/TangRepdimCe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Qiyue Tang ([hexagon:2612.00441v1](https://hexagonmath.org/2612.00441v1)) constructs counterexamples disproving Auslander's 1971 bound `rep.dim(A) <= gl.dim(A) + 2`, Xi's 2002 bound of 3, five open Bielefeld 2008 questions, and Happel-Zacharia (2012).

## Our Verified Contribution

1. **Universal Auslander-Bound Refutation Gap & Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `tang_repdim_ce` (`1 <= glDim`, `glDim + 3 <= repDim -> 4 <= repDim`, `glDim + 2 < repDim`, `1 <= repDim - (glDim + 2)`) and certifies `(glDim=2 => cap=4 < repDim=5)` with zero axioms.
2. **Exact Rational Auslander Exceedance Ratio Audit (Python `0/0/0`):** checks `rep.dim / (gl.dim + 2) > 1` across counterexample families.
