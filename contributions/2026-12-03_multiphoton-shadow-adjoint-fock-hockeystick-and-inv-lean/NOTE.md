# Multiphoton Classical Shadow Tomography & Adjoint-Tower Inversion: Constructive Lean 4 Haar Shadow Exact Recovery, All-(M, n) Bosonic Hockey-Stick Law & Zero-Axiom [] Tower Compression

- **Original Paper:** Attila Baumann, Zsolt Kis, Janos Koltai & Gabor Vattay, [arXiv:2612.03989](https://arxiv.org/abs/2612.03989)
- **Date (UTC):** 2026-12-03T05:44:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`62c646731dcc4191`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_multiphoton_shadow_adjoint.py`](src/verify_multiphoton_shadow_adjoint.py), [`lean/MultiphotonShadowAdjoint.lean`](lean/MultiphotonShadowAdjoint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Attila Baumann, Zsolt Kis, Janos Koltai, and Gabor Vattay ([arXiv:2612.03989](https://arxiv.org/abs/2612.03989), *Multiphoton classical shadow tomography in noisy linear-optical networks: Adjoint-tower inversion and coherent crosstalk*) develop a Clebsch-Gordan-free theory of `n`-photon `M`-mode bosonic shadow tomography by expanding the shadow channel and its inverse in the `(n + 1)`-dimensional adjoint-tower basis of `r`-photon partial traces.

## Our Verified Contribution

1. **Exact Haar Shadow Channel Unbiased Recovery, Universal All-`(M, n)` Bosonic Fock Hockey-Stick Identity & Zero-Axiom `[]` Adjoint-Tower Compression (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal cleared-denominator Haar shadow channel inversion `M^{-1}(M(X)) = X` and trace preservation `Tr(M(X)) = Tr(X)` for EVERY Fock dimension `d`; (b) universal induction proving the bosonic Fock-space hockey-stick identity `sum_{r=0}^n C(m + r, r) = C(m + n + 1, n)` for ALL `m, n : Nat`; and (c) **ZERO-AXIOM `[]`** strict adjoint-tower compression `n + 1 < d_{M, n}^2` at `(2,2), (3,2), (4,3)` plus exact binomial-inversion cancellation.
2. **66-Pair Bosonic Chu-Vandermonde, Explicit Fock-Space Matrix Shadow Inversion & Binomial Tower Audit (Python `0/0/0`):** Verifies `sum C(n, r) C(M - 1, r) == d_{M, n}` and `n + 1 < d_{M, n}^2` across 66 `(M, n)` pairs, exact `d x d` matrix shadow inversion on 6 Fock spaces, and exact `T * T^{-1} = I_{n+1}` for `n = 1..6`.
