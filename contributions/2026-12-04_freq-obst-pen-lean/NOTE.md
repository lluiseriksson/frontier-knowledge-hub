# Frequency-Controlled Penetration and Scattering of Driven Particles at Obstacle Lattices: Constructive Lean 4 Universal Lattice-Scattering Split proving incident driven particles `nTot` divided into lattice-penetrating particles `nPen` and reflected/scattered particles `1 <= nScat` (`nPen + nScat = nTot`) satisfies `nPen < nTot` and `nTot - nPen = nScat`.

- **Original Paper:** Galor Geva, Arin Escobar, Laura R. Arriaga et al., [arXiv:2611.37791](https://arxiv.org/abs/2611.37791)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bdca207e2faf1190`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_freq_obst_pen.py`](src/verify_freq_obst_pen.py), [`lean/FreqObstPen.lean`](lean/FreqObstPen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Galor Geva, Arin Escobar, Laura R. Arriaga et al. ([arXiv:2611.37791](https://arxiv.org/abs/2611.37791), *Frequency-Controlled Penetration and Scattering of Driven Particles at Obstacle Lattices*) study Frequency-Controlled Penetration and Scattering of Driven Particles at Obstacle Lattices.

## Our Verified Contribution

1. **Universal Lattice-Scattering Split proving incident driven particles `nTot` divided into lattice-penetrating particles `nPen` and reflected/scattered particles `1 <= nScat` (`nPen + nScat = nTot`) satisfies `nPen < nTot` and `nTot - nPen = nScat`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Driven-Particle Obstacle-Lattice Transmitted-vs-Backscattered Flux Conservation) (Python `0/0/0`, `bdca207e2faf1190`):** exact-Q/integer verification.
