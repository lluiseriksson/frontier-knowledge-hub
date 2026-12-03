# Fundamental Groups of Berberings of Peano Continua: Zero-Axiom [] Lean 4 Quotient Epimorphism Uniqueness, Hawaiian Earring Inverse-Limit Rigidity & Free-Group Cancellation Parity

- **Original Paper:** Adam Call, Logan Kennedy, Curtis Kent & Shogo Starr, [arXiv:2612.02239](https://arxiv.org/abs/2612.02239)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb6f64c80845c071`), Lean 4.36.0 `3/3` (`2` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_berbering_hawaiian_earring.py`](src/verify_berbering_hawaiian_earring.py), [`lean/BerberingHawaiianEarring.lean`](lean/BerberingHawaiianEarring.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adam Call, Logan Kennedy, Curtis Kent, and Shogo Starr ([arXiv:2612.02239](https://arxiv.org/abs/2612.02239), *Fundamental groups of berberings of Peano continua*) prove homotopy-invariance of Eda's berbering `BX`, show `pi_1(BX)` is a quotient of the fundamental group of a 1-dimensional space, and characterize when homomorphisms `pi_1(BX) -> pi_1(H)` into the Hawaiian earring group are induced by continuous maps.

## Our Verified Contribution

1. **Zero-Axiom `[]` Quotient Uniqueness, Hawaiian-Earring Inverse-Limit Rigidity & Free-Group Reduction Parity (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** surjective quotient epimorphism uniqueness: any two homomorphisms `f1, f2 : Q -> H` agreeing after `pi : G ->> Q` coincide identically on `Q`; (b) **ZERO-AXIOM `[]`** Hawaiian-earring inverse-limit (`varprojlim_n F_n`) morphism rigidity: coordinate equality across all finite retractions enforces retracted equality and any finite-level separation separates threads globally; and (c) exact free-group one-step cancellation length monotonicity `(cancelOnce w).length <= w.length` and length parity invariance `mod 2`.
2. **441-Check Free-Group Retraction & Hawaiian-Earring Thread Audit (Python `0/0/0`):** Audits `294` retraction homomorphism checks `r_m(u*v) == r_m(u)*r_m(v)` on `F_5`, `147` inverse-system compatibility checks `r_k(r_m(w)) == r_k(w)`, and explicit infinite null-sequence Hawaiian-earring threads.
