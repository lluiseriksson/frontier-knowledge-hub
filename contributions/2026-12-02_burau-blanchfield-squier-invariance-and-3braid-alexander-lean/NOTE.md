# Blanchfield Pairings from the Burau Representation: Exact Squier Pairing Invariance, Braid Relation & Zero-Axiom Positive 3-Braid Alexander Cert in Lean 4

- **Original Paper:** Koki Yanagida, [arXiv:2612.02280](https://arxiv.org/abs/2612.02280)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a94cc4a66f22b88`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_burau_blanchfield_sharp.py`](src/verify_burau_blanchfield_sharp.py), [`lean/BurauBlanchfieldSharp.lean`](lean/BurauBlanchfieldSharp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Koki Yanagida ([arXiv:2612.02280](https://arxiv.org/abs/2612.02280), *Blanchfield pairings from the Burau representation and the topological slice genus of positive 3-braid knots*) establishes the integral comparison `thm:comparison` between Goldschmidt's Burau pairing and the Blanchfield pairing and proves Theorem `thm:intro-B` computing signature jumps via the Hermitian derivative form `Gamma_omega(x,y) = x^* Omega(omega) dot{M}_gamma(omega) y` induced by the Squier form `Omega(t)` on the reduced Burau representation `M_gamma(t)`.

## Our Verified Contribution

1. **Reduced 3-Strand Burau Braid Relation, Determinants & Exact Squier Pairing Invariance (Lean 4):** Proves `B_1(t) B_2(t) B_1(t) = B_2(t) B_1(t) B_2(t)` and `det(B_i) = -t`, `det(S(t)) = 1 + t + t^2` identically over `Int`, proves exact Squier invariance `B_i(u)^T S(t) B_i(t) = S(t)` for ALL `(t, u)` with `t*u = 1` (`i = 1, 2`), and gives a zero-axiom (`[]`) Alexander polynomial kernel cert for `3_1`, `8_{19} = T(3,4)`, and `10_{124} = T(3,5)`.
2. **Exact `Z[t, t^{-1}]` Skew-Hermitian `Omega(t)` & 10-Knot Derivative-Hermitian Audit (Python `0/0/0`):** Constructs `Omega(t) = (1 - t^{-1}) S(t)`, verifies `Omega^*(t) = -Omega(t)` and the exact polynomial derivative identity `M^* Omega (t M') - (t M')^* Omega M = t Omega' - M^* (t Omega') M` (proving Hermiticity of `Gamma_omega` on `ker(I - M)`!) plus exact Alexander factorizations across `10` positive 3-braid knots.
