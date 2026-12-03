# Landscape of the Log-Concave Volume Functional: Constructive Lean 4 Universal 2D Aleksandrov-Fenchel Coercivity Identity, Strong-Concavity Gradient Coercivity & Zero-Axiom [] Pascal Log-Concavity Kernel

- **Original Paper:** Joao Miguel Machado, Quentin Merigot, Joao P. G. Ramos, [arXiv:2612.03813](https://arxiv.org/abs/2612.03813)
- **Date (UTC):** 2026-12-03T09:22:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`56e6fa37228d5377`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_logconcave_volume_coercivity.py`](src/verify_logconcave_volume_coercivity.py), [`lean/LogConcaveVolumeCoercivity.lean`](lean/LogConcaveVolumeCoercivity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joao Miguel Machado, Quentin Merigot, and Joao P. G. Ramos ([arXiv:2612.03813](https://arxiv.org/abs/2612.03813), *On the landscape of the log-concave volume functional*) study geometric coercivity, criticality, and optimization landscapes of volume functionals on log-concave densities.

## Our Verified Contribution

1. **Universal 2D Aleksandrov-Fenchel Coercivity `(ad+bc)^2 - 4*abcd = (ad-bc)^2 >= 0`, Universal Strong-Concavity Gradient Coercivity & Zero-Axiom `[]` Pascal Row-6 Log-Concavity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact mixed-volume quadratic excess vanishing iff homothetic, proves `<-2x - (-2y), x-y> = -2*(x-y)^2 <= 0`, and certifies Pascal row `n=6` log-concavity with zero axioms.
2. **625-Box Aleksandrov-Fenchel, Brunn-Minkowski Midpoint Gap & `n=2..15` Binomial Log-Concavity Audit (Python `0/0/0`):** verifies exact quadratic excess over 625 rectangle pairs and strict midpoint Brunn-Minkowski gap `25/2 > 25/4`.
