# Compact Lie Group Actions on Calabi-Yau Manifolds: Constructive Lean 4 Universal CY3 Betti-Hodge Euler & Hirzebruch chi_y Identity, Mirror Sign Flip & Zero-Axiom [] Quintic/K3 Kernel

- **Original Paper:** Fei Han, Ping Li, Kefeng Liu, Yang Shen, [arXiv:2612.03214](https://arxiv.org/abs/2612.03214)
- **Date (UTC):** 2026-12-03T11:43:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`db57862aa2c7eb02`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_calabi_yau_hodge_mirror_euler.py`](src/verify_calabi_yau_hodge_mirror_euler.py), [`lean/CalabiYauHodgeMirrorEuler.lean`](lean/CalabiYauHodgeMirrorEuler.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fei Han, Ping Li, Kefeng Liu, and Yang Shen ([arXiv:2612.03214](https://arxiv.org/abs/2612.03214), *Compact Lie group actions on Calabi--Yau and canonically polarized manifolds*) establish rigidity and vanishing theorems for compact Lie group actions on Calabi-Yau and canonically polarized manifolds.

## Our Verified Contribution

1. **Universal CY3 Betti-to-Hodge Euler Characteristic `chi = 2*(h^{1,1} - h^{2,1})` & Hirzebruch `chi_y` Identity, Universal Mirror Euler Sign Flip & Zero-Axiom `[]` Quintic/Schoen/K3 Invariants Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `chi_{-1} = 2*(h^{1,1} - h^{2,1})`, `chi_1 = 0`, and mirror negation.
2. **5-Manifold CY3 (`Quintic, Mirror, Schoen, Tian-Yau, CICY`) & K3 Surface `(chi=24, Todd=2, tau=-16)` Audit (Python `0/0/0`):** certifies exact Hodge-Betti invariants and `b_1 = 0` Bochner obstruction.
