# Sweep #7303 — Frequency-Controlled Penetration and Scattering of Driven Particles at Obstacle Lattices: Constructive Lean 4 Universal Lattice-Scattering Split proving incident driven particles `nTot` divided into lattice-penetrating particles `nPen` and reflected/scattered particles `1 <= nScat` (`nPen + nScat = nTot`) satisfies `nPen < nTot` and `nTot - nPen = nScat`. (`arXiv:2611.37791`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Galor Geva, Arin Escobar, Laura R. Arriaga et al. ([arXiv:2611.37791](https://arxiv.org/abs/2611.37791))
- **Contribution:** `contributions/2026-12-04_freq-obst-pen-lean` (#7041)
- **Verification:** Python `0/0/0` (`bdca207e2faf1190`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Lattice-Scattering Split proving incident driven particles `nTot` divided into lattice-penetrating particles `nPen` and reflected/scattered particles `1 <= nScat` (`nPen + nScat = nTot`) satisfies `nPen < nTot` and `nTot - nPen = nScat`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Driven-Particle Obstacle-Lattice Transmitted-vs-Backscattered Flux Conservation) (`0/0/0`):** exact arithmetic audit (`bdca207e2faf1190`).
