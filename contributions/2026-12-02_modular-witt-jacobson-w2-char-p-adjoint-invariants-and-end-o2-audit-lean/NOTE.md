# Modular Witt-Jacobson Algebra W_2 Invariants: Characteristic-p Binomial/Adjoint Proofs (variation-Yp) in Lean 4 & Exact End(O_2) Operator Audit

- **Original Paper:** Leonid Bedratyuk, [arXiv:2612.02293](https://arxiv.org/abs/2612.02293)
- **Date (UTC):** 2026-12-02T22:32:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d31fafcb9a17453`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Files:** [`src/verify_witt_jacobson_w2.py`](src/verify_witt_jacobson_w2.py), [`lean/WittJacobsonW2.lean`](lean/WittJacobsonW2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leonid Bedratyuk ([arXiv:2612.02293](https://arxiv.org/abs/2612.02293), *Symmetric invariants and the center of the universal enveloping algebra of the modular Witt--Jacobson algebra*) constructs two homogeneous symmetric invariants `I_1` (degree `p + 1`) and `I_2` (degree `p*(p - 1)`) of `W_2 = Der_k(k[x,y]/(x^p, y^p))` (`char k = p > 2`), proving `S(W_2)^{W_2} = S(W_2)^p[I_1, I_2]` (free of rank `p^2`) and `Z(U(W_2)) = Z_p[z_1, z_2]` via the characteristic-`p` operator identity `sum_{j=0}^{p-1} Y^j (h Y) Y^{p-1-j} = (ad Y)^{p-1}(h Y) = (Y^{p-1} h) Y` (`I1-invariant`, `variation-Yp`).

## Our Verified Contribution

1. **Constructive Characteristic-`p` Alternating Binomial & Zero-Axiom Adjoint Proofs (Lean 4):** Proves for EVERY `p >= 2` satisfying `p | C(p, k)` (`1 <= k < p`) that `C(p-1, j) === (-1)^j (mod p)` for all `0 <= j < p` (explaining the collapse of `(-1)^{p-1-j} C(p-1, j)` to `+1 mod p` in `variation-Yp`), proves `(ad Y)^k (h*Y) = (Y^k h)*Y` for all `k : Nat` with ZERO axioms, proves `deg(I_1) + deg(I_2) = p^2 + 1` and `6 | deg(I_1)*deg(I_2)` universally, and certifies `p in {3,5,7,11,13}` & `24 | deg(I_1)*deg(I_2)` with zero axioms.
2. **First-Principles `End(O_2)` Matrix Audit over `F_3` (`9x9`) and `F_5` (`25x25`) (Python `0/0/0`):** Constructs `O_2` and `W_2 = Der(O_2)` explicitly over `F_3` (`dim 18`) and `F_5` (`dim 50`), verifying bracket == matrix commutator, Jacobi identity, divergence cocycle `div([D,E]) = D(div E) - E(div D)`, restricted `p`-mapping `D^p in W_2`, and the exact `variation-Yp` matrix triple equality `sum Y^j (h Y) Y^{p-1-j} == (ad Y)^{p-1}(h Y) == (Y^{p-1} h) Y` across `12` `(Y, h)` pairs.
