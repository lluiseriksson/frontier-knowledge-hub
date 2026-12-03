# Indefinite QR Factorization & Indefinite Stiefel Manifold: Constructive Lean 4 Universal J-Orthogonality Q^T J Q = D^2*J, Universal Hyperbolic Minkowski-Norm Preservation & Zero-Axiom [] (5/3,4/3) Boost Kernel

- **Original Paper:** Dinh Van Tiep, Nguyen Thanh Son, [arXiv:2612.03409](https://arxiv.org/abs/2612.03409)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`785a88bdf1f5e7f5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_indefinite_stiefel_qr.py`](src/verify_indefinite_stiefel_qr.py), [`lean/IndefiniteStiefelQr.lean`](lean/IndefiniteStiefelQr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dinh Van Tiep and Nguyen Thanh Son ([arXiv:2612.03409](https://arxiv.org/abs/2612.03409), *Indefinite QR factorization based retraction and application to first-order optimization methods on the indefinite Stiefel manifold*) construct indefinite QR factorizations B = QR with Q^T A Q = J to build retractions and vector transports on iSt_{A,J}(k, n).

## Our Verified Contribution

1. **Universal `J`-Orthogonality (`Q^T J Q = D^2 * J` for `J = diag(1, -1)`), Universal Minkowski-Norm Preservation under `B = Q * R` (`(a*u + b*v)^2 - (b*u + a*v)^2 = u^2 - v^2` whenever `a^2 - b^2 = 1`) & Zero-Axiom `[]` `(5/3, 4/3)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact indefinite Stiefel manifold invariance.
2. **Exact-Q `(5/3, 4/3)` Hyperbolic Boost & `B^T J B = R^T J R` Gram Audit (Python `0/0/0`):** certifies exact rational indefinite QR preservation.
