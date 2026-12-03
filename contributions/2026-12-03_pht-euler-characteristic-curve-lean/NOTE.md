# Visualising Persistence Transforms & Bifurcation Sets (BouquetPHT): Constructive Lean 4 Universal Directional Height Linearity & Antipodal Duality, Universal ECC Critical-Jump Law & Zero-Axiom [] Convex-vs-Nonconvex PHT Kernel

- **Original Paper:** Erin Chambers, Shankha Shubhra Mukherjee, Rohit Roy, Mathijs Wintraecken, [arXiv:2612.03893](https://arxiv.org/abs/2612.03893)
- **Date (UTC):** 2026-12-03T11:43:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f96019d8b1f631c4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_pht_euler_characteristic_curve.py`](src/verify_pht_euler_characteristic_curve.py), [`lean/PHTEulerCharacteristicCurve.lean`](lean/PHTEulerCharacteristicCurve.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Erin Chambers, Shankha Shubhra Mukherjee, Rohit Roy, and Mathijs Wintraecken ([arXiv:2612.03893](https://arxiv.org/abs/2612.03893), *Visualising persistence transforms and bifurcation sets: Bouquet2D and BouquetPHT*) visualize persistent homology transforms (PHT) and directional bifurcation sets of 2D shapes.

## Our Verified Contribution

1. **Universal Directional Height Projection Linearity & Antipodal Duality `h_{-v}(p) = -h_v(p)`, Universal Euler Characteristic Curve (ECC) Critical-Vertex Jump Law `Delta ECC = dv - de + df` & Zero-Axiom `[]` Convex-Triangle (`ECC = 1`) vs Non-Convex V-Shape (`ECC = 2 -> 1`) PHT Separation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively how directional sublevel filtrations distinguish non-convex geometry.
2. **5-Direction Filled-Triangle ECC Invariance & Non-Convex V-Shape Downward 2-Component Detection Audit (Python `0/0/0`):** certifies exact directional Euler curves.
