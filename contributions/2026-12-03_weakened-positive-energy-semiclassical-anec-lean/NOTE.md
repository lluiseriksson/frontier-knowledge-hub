# Positive Energy Theorem with Weakened Energy Conditions in Semiclassical Gravity: Constructive Lean 4 Universal Perfect-Fluid NEC Identity, DEC -> WEC -> NEC Hierarchy & Zero-Axiom [] Weakened ANEC Kernel

- **Original Paper:** Eduardo Hafemann, Eleni-Alexandra Kontou, Joshua A. Procter, [arXiv:2612.03733](https://arxiv.org/abs/2612.03733)
- **Date (UTC):** 2026-12-03T10:29:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e55feffc96910bc7`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_weakened_positive_energy_semiclassical.py`](src/verify_weakened_positive_energy_semiclassical.py), [`lean/WeakenedPositiveEnergySemiclassical.lean`](lean/WeakenedPositiveEnergySemiclassical.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eduardo Hafemann, Eleni-Alexandra Kontou, and Joshua A. Procter ([arXiv:2612.03733](https://arxiv.org/abs/2612.03733), *Positive energy theorem with weakened energy conditions and applications in semiclassical gravity*) establish positive-energy theorems under averaged/weakened energy conditions applicable to semiclassical quantum stress tensors.

## Our Verified Contribution

1. **Universal Perfect-Fluid Null Energy Condition Identity `T_{ab} k^a k^b = (rho+p)*k0^2 >= 0`, Universal `DEC -> WEC -> NEC` Implication Hierarchy & Zero-Axiom `[]` Weakened ANEC Separation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively null stress-tensor contraction positivity from `rho + p >= 0`, proves `|p| <= rho => rho >= 0 & rho+p >= 0`, and certifies exact weakened/weighted ANEC positivity despite negative pointwise stress energy with zero axioms.
2. **4-Null-Vector NEC, de Sitter SEC Separation, Weakened ANEC & Hawking ADM Mass Positivity Audit (Python `0/0/0`):** certifies exact rational ANEC positivity (`+5`, weighted `+3/4`) and exact Hawking-Schwarzschild mass `m_H = M > 0`.
