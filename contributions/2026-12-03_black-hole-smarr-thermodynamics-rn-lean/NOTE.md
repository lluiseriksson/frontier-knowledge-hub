# Thermodynamic Consistency of Parameterized Black Holes: Constructive Lean 4 Universal Reissner-Nordstrom Smarr Relation, Differential First Law & Zero-Axiom [] Davies Phase-Transition Kernel

- **Original Paper:** Vedant Vaibhav Bhatt, Che-Yu Chen, Chiang-Mei Chen, Nobuyoshi Ohta, [arXiv:2612.03716](https://arxiv.org/abs/2612.03716)
- **Date (UTC):** 2026-12-03T10:29:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5cfac30c0555b75b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_black_hole_smarr_thermodynamics.py`](src/verify_black_hole_smarr_thermodynamics.py), [`lean/BlackHoleSmarrThermodynamics.lean`](lean/BlackHoleSmarrThermodynamics.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vedant Vaibhav Bhatt, Che-Yu Chen, Chiang-Mei Chen, and Nobuyoshi Ohta ([arXiv:2612.03716](https://arxiv.org/abs/2612.03716), *Thermodynamic consistency of parameterized black holes*) analyze Smarr relations, first-law integrability, and thermodynamic consistency for parameterized black-hole geometries.

## Our Verified Contribution

1. **Universal Reissner-Nordstrom Smarr Relation `2*T*S + Phi*Q = M`, Universal Differential First Law `dM = T dS + Phi dQ` & Zero-Axiom `[]` Davies Heat-Capacity Transition (`3 r_- = r_+`) & Christodoulou-Ruffini Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the cleared Smarr identity and exact differential first law across all horizon radii `(r_+, r_-)` and variations, plus zero-axiom certification of the Davies phase transition.
2. **35-Pair RN Smarr + Christodoulou-Ruffini Irreducible Mass, Exact Differential First Law & Davies Sign-Flip Audit (Python `0/0/0`):** certifies exact rational black-hole thermodynamic identities across extremal and non-extremal regimes.
