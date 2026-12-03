# Simulation-based evaluation of 4D track reconstruction performance for a prototype time-of-flight ion Computed Tomography setup using Corryvreckan: Constructive Lean 4 Universal ion-CT Water-Equivalent Path Length (`WEPL = s1 * d1 + s2 * d2`) monotonicity theorem

- **Original Paper:** Harald Handerkas, Tetyana Galatyuk, Yevhen Kozymka, Julia Müllner, Jerzy Pietraszko, Thomas Bergauer, [arXiv:2612.01185](https://arxiv.org/abs/2612.01185)
- **Date (UTC):** 2026-12-03T22:41:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ad153f9218bc1799`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ion_ct_wepl.py`](src/verify_ion_ct_wepl.py), [`lean/IonCtWepl.lean`](lean/IonCtWepl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Harald Handerkas, Tetyana Galatyuk, Yevhen Kozymka, Julia Müllner, Jerzy Pietraszko, Thomas Bergauer ([arXiv:2612.01185](https://arxiv.org/abs/2612.01185), *Simulation-based evaluation of 4D track reconstruction performance for a prototype time-of-flight ion Computed Tomography setup using Corryvreckan*) study Simulation-based evaluation of 4D track reconstruction performance for a prototype time-of-flight ion Computed Tomography setup using Corryvreckan.

## Our Verified Contribution

1. **Universal ion-CT Water-Equivalent Path Length (`WEPL = s1 * d1 + s2 * d2`) monotonicity theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-of-Flight Ion Computed Tomography (`4D Tracking`): Two-Layer WEPL Additivity) (Python `0/0/0`, `ad153f9218bc1799`):** exact-Q/integer verification.
