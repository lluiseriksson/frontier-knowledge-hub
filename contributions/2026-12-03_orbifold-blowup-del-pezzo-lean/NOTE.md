# Semisimple Orbifold Quantum Cohomology & Smooth-Point Blow-Ups: Constructive Lean 4 Universal Weighted Hypersurface Fano Adjunction Index, Universal Smooth-Blow-Up Noether Invariance K^2 + e & Zero-Axiom [] X_10 in P(1,2,3,5) Kernel

- **Original Paper:** Alex Junior Gomez Saltachin, [arXiv:2612.02662](https://arxiv.org/abs/2612.02662)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b563bba008b1d63d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_orbifold_blowup_del_pezzo.py`](src/verify_orbifold_blowup_del_pezzo.py), [`lean/OrbifoldBlowupDelPezzo.lean`](lean/OrbifoldBlowupDelPezzo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alex Junior Gomez Saltachin ([arXiv:2612.02662](https://arxiv.org/abs/2612.02662), *Semisimple orbifold quantum cohomology and blow-ups at smooth points*) proves preservation of generic semisimplicity under smooth-point blow-ups of orbifold surfaces including log del Pezzo hypersurfaces X_10 in P(1,2,3,5).

## Our Verified Contribution

1. **Universal Weighted Projective Hypersurface Fano Adjunction (`d < sum w_i -> I_F > 0, K < 0`), Universal Smooth-Point Blow-Up Noether Invariance `(K^2 - r) + (e + r) = K^2 + e` & Zero-Axiom `[]` `X_10 in P(1,2,3,5)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively Fano adjunction and blow-up Noether invariance.
2. **`X_10 in P(1,2,3,5)` Fano Index (`11 - 10 = 1`) & `r = 0..8` Smooth-Blow-Up Noether Audit (`12`) (Python `0/0/0`):** certifies exact algebraic-surface invariants.
