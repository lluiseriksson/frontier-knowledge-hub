# Multimessenger probes of the galactic to extragalactic cosmic-ray transition: Constructive Lean 4 Universal Transition-Flux Conservation proving total EeV cosmic-ray intensity `jTot = jGal + jExg` combining heavy Galactic tail `jGal` and emerging extragalactic flux `1 <= jExg` satisfies `jGal < jTot` and `jTot - jGal = jExg`.

- **Original Paper:** Clément Prévotat, Rafael Alves Batista, Dmitri Semikoz et al., [arXiv:2611.37878](https://arxiv.org/abs/2611.37878)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea1dadc8db11c7ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gal_exgal_cr.py`](src/verify_gal_exgal_cr.py), [`lean/GalExgalCr.lean`](lean/GalExgalCr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Clément Prévotat, Rafael Alves Batista, Dmitri Semikoz et al. ([arXiv:2611.37878](https://arxiv.org/abs/2611.37878), *Multimessenger probes of the galactic to extragalactic cosmic-ray transition*) study Multimessenger probes of the galactic to extragalactic cosmic-ray transition.

## Our Verified Contribution

1. **Universal Transition-Flux Conservation proving total EeV cosmic-ray intensity `jTot = jGal + jExg` combining heavy Galactic tail `jGal` and emerging extragalactic flux `1 <= jExg` satisfies `jGal < jTot` and `jTot - jGal = jExg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Galactic-to-Extragalactic Cosmic-Ray Ankle-Transition Flux Partition) (Python `0/0/0`, `ea1dadc8db11c7ef`):** exact-Q/integer verification.
