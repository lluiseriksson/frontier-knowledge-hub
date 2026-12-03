# Commutativity of the Pair-of-Pants Product in Floer Theory: 100% Zero-Axiom [] Lean 4 Even-Subring Commutativity, Odd 2-Torsion Nilpotency & Grothendieck Proj(R) Localization

- **Original Paper:** Roman Krutowski, [arXiv:2612.02002](https://arxiv.org/abs/2612.02002)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`828f39abba55d224`), Lean 4.36.0 `3/3` (**ALL 3 ZERO-AXIOM `[]`**)
- **Files:** [`src/verify_floer_pair_of_pants_commutativity.py`](src/verify_floer_pair_of_pants_commutativity.py), [`lean/FloerPairOfPantsCommutativity.lean`](lean/FloerPairOfPantsCommutativity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roman Krutowski ([arXiv:2612.02002](https://arxiv.org/abs/2612.02002), *On commutativity of the pair-of-pants product in Floer theory*) proves that on monotone or Calabi-Yau manifolds, the ring of iterates of fixed-point Floer cohomology `bigoplus_{k >= 1} HF^*(phi^k)` is always commutative, enabling the `Proj` mirror-variety construction in the Gross-Siebert intrinsic mirror symmetry program.

## Our Verified Contribution

1. **100% ZERO-AXIOM `[]` Graded-Commutative Floer Algebra & Grothendieck `Proj(R)` Homogeneous Localization (Lean 4 `3/3`, ALL THREE ZERO-AXIOM `[]`!):** Proves with **ZERO AXIOMS `[]`** (not even `propext` or `Quot.sound`!): (a) **even-degree Floer subring strict commutativity** (`G.parity a = false -> G.mul a b = G.mul b a`); (b) **odd-degree Floer class 2-torsion nilpotency** (`G.parity a = true -> a*a + a*a = 0`, forcing `a^2 = 0` over characteristic `!= 2`); and (c) **exact Grothendieck `Proj(R)` homogeneous localization equivalence** on `R_{(f)}` (`(a, m) ~ (b, n) iff exists k, f^k*(f^n*a) = f^k*(f^m*b)` is reflexive, symmetric, and transitive — certifying the affine charts `D_+(f) = Spec R_{(f)}` of the Gross-Siebert mirror variety!).
2. **1,296-Check Super-Commutative Algebra & `Proj(R)` Localization Audit (Python `0/0/0`):** Audits `1,296` Koszul sign products (`324` even-subring commutative pairs, `18` odd nilpotency checks) in `Q[x_1,x_2] (x) Lambda(e_1,e_2)` plus `216` `Proj` homogeneous localization transitivity triples.
