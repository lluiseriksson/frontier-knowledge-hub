# Exotic Hyperbolic Groups & Kaplansky Conjectures: Zero-Axiom Lean 4 Direct-Finiteness / Idempotent / Zero-Divisor Implication Chain & 2x2 Matrix DF

- **Original Paper:** Winston Lee & Alexei Miasnikov, [arXiv:2612.02155](https://arxiv.org/abs/2612.02155)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c882d213047c204`), Lean 4.36.0 `3/3` (`2` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_kaplansky_direct_finiteness.py`](src/verify_kaplansky_direct_finiteness.py), [`lean/KaplanskyDirectFiniteness.lean`](lean/KaplanskyDirectFiniteness.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Winston Lee and Alexei Miasnikov ([arXiv:2612.02155](https://arxiv.org/abs/2612.02155), *Exotic torsion-free hyperbolic groups from a new model of random groups I: Kaplansky's conjectures, non-soficity and non-residual finiteness*) construct random torsion-free hyperbolic groups whose positive-characteristic group algebras have zero divisors or fail direct finiteness (`a b = 1` with `b a ≠ 1`).

## Our Verified Contribution

1. **Zero-Axiom Kaplansky Ring Metatheory & `M_2(ℤ)` Direct Finiteness (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Over ANY unital associative ring `URing R`: (a) **ZERO-AXIOM `[]`** constructive failure decomposition: whenever `a b = 1` and `b a ≠ 1`, the element `e = 1 - b a` is SIMULTANEOUSLY a nontrivial idempotent (`e^2 = e`, `e ≠ 0`, `e ≠ 1`) AND a two-sided nonzero zero-divisor (`e b = 0`, `a e = 0`); (b) **ZERO-AXIOM `[]`** domain implication: no nonzero zero-divisors implies BOTH trivial idempotents AND direct finiteness; and (c) exact direct finiteness `A B = I → B A = I` for all `2×2` integer matrices via adjugate determinant cancellation.
2. **615-Check `M_2(F_p)` Direct-Finiteness & Shift-Operator Witness Audit (Python `0/0/0`):** Exhaustively audits all 534 invertible matrices in `M_2(F_2), M_2(F_3), M_2(F_5)`, 4 shift-operator non-DF idempotent/ZD witnesses, and 77 `F_p` idempotent checks.
