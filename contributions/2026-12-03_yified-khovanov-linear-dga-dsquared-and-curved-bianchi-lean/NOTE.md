# y-ified Khovanov Homology & Koszul Duality: Constructive Lean 4 Dimension-Universal Lemma lem:d-squared (bc=0, b^2=0) & Zero-Axiom Curved DGA Bianchi Identity

- **Original Paper:** Taketo Sano, [arXiv:2612.02249](https://arxiv.org/abs/2612.02249)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e1b2d80dd392ca08`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_linear_curved_dga.py`](src/verify_linear_curved_dga.py), [`lean/LinearCurvedDGA.lean`](lean/LinearCurvedDGA.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taketo Sano ([arXiv:2612.02249](https://arxiv.org/abs/2612.02249), *`y`-ified Khovanov homology, Koszul duality, and knot concordance*) characterizes linear dgas `d(α_i) = c_i + sum_j b_{ij} α_j` (`def:linear-dga`, `Lemma lem:d-squared`, `eqn:d-squared`: `d^2 = 0 <-> b c = 0 ∧ b^2 = 0`) and their Koszul-dual curved dgas (`def:curved-dga`, `eqn:curved-dga`: `d_Λ^2(ζ) = [Z, ζ]`, `d_Λ(Z) = 0`).

## Our Verified Contribution

1. **Dimension-Universal `Lemma lem:d-squared` & Zero-Axiom Curved DGA Bianchi Theorem (Lean 4):** Proves constructively (`0 Classical.choice`): (a) for EVERY `m : Nat`, `b : Nat -> Nat -> Int`, and `c : Nat -> Int`, `d^2(α_i) = (b c)_i + sum_k (b^2)_{ik} α_k`, and `(b c = 0 ∧ b^2 = 0) -> d^2 = 0` on EVERY linear element; AND (b) over ANY curved associative algebra `(Λ, d, Z)` with **ZERO axioms (`[]`)**, proves the exact commutator-Leibniz law `[Z, a b] = [Z, a] b + a [Z, b]` AND Bianchi commutation `d(Z) = 0 -> d([Z, a]) = [Z, d(a)]`!
2. **729-Pair `lem:d-squared` & 64-Case Curved-DGA Matrix Audit (Python `0/0/0`):** Exhaustively audits `729` integer `(b, c)` pairs (`33` exact `d^2 = 0` solutions) and `64` curved-DGA `3x3` matrix Leibniz & Bianchi checks.
