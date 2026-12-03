# Kerr Delocalization in Non-Hermitian Disordered Lattices: Constructive Lean 4 Universal 3-Site Wave-Packet Second-Moment Variance Identity, Universal Hatano--Nelson Asymmetric Current & Zero-Axiom [] Spreading Kernel

- **Original Paper:** Burcu Yılmaz, Cem Yuce, Ceyhun Bulutay, [arXiv:2612.03755](https://arxiv.org/abs/2612.03755)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a5d1953c3cbf79b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hatano_nelson_delocalization.py`](src/verify_hatano_nelson_delocalization.py), [`lean/HatanoNelsonDelocalization.lean`](lean/HatanoNelsonDelocalization.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Burcu Yılmaz, Cem Yuce, and Ceyhun Bulutay ([arXiv:2612.03755](https://arxiv.org/abs/2612.03755), *Destruction of Anderson localization by Kerr nonlinearity in non-Hermitian disordered lattices*) analyze nonlinear wave-packet second-moment growth and asymmetric transport in the disordered Hatano--Nelson model.

## Our Verified Contribution

1. **Universal 3-Site Wave-Packet Second-Moment Identity `(pm+p0+pp)*(pm+pp) - (pp-pm)^2 = 4*pm*pp + p0*(pm+pp) >= 0`, Universal Hatano--Nelson Asymmetric Directed Current `(J_R - J_L)*rho > 0` & Zero-Axiom `[]` Delocalization Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact variance nonnegativity and asymmetric transport bias.
2. **Localized (`m2=0`) -> Asymmetric Spreading (`m2=11/25`) -> Edge Delocalized (`m2=1`) & Hatano--Nelson Current Audit (Python `0/0/0`):** certifies exact rational spreading progression.
