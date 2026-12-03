# 3D Dirac Resonances in the Infinite Mass Limit: Constructive Lean 4 MIT Bag Zero-Flux Confinement, Clifford Dispersion & Mass-Barrier Gap Monotonicity

- **Original Paper:** Henry Dumant, [arXiv:2612.02424](https://arxiv.org/abs/2612.02424)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb9346c08e52df39`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_dirac_mit_bag_limit.py`](src/verify_dirac_mit_bag_limit.py), [`lean/DiracMitBagLimit.lean`](lean/DiracMitBagLimit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Henry Dumant ([arXiv:2612.02424](https://arxiv.org/abs/2612.02424), *Resonances in the infinite mass limit*) derives a boundary-layer resolvent expansion for 3D Dirac operators with a large mass barrier, refining convergence toward the MIT bag model and proving exponentially small resonance widths in the well-in-the-island configuration.

## Our Verified Contribution

1. **MIT Bag Zero-Flux Confinement, 3D Relativistic Dispersion & Mass-Barrier Gap Monotonicity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) abstract MIT bag zero normal probability current: whenever the boundary operator `B` anticommutes with the normal current bilinear form (`J(B u, v) + J(u, B v) = 0`) and `B psi = psi`, normal current `J(psi, psi) = 0` identically (exact infinite-mass confinement!); (b) 3D relativistic dispersion `|p|^2 + m^2 >= m^2` and strict mass-gap growth `0 < m_1^2 - E^2 < m_2^2 - E^2` for `0 <= E < m_1 < m_2`; and (c) explicit `2x2` Dirac-Clifford anticommutation `{sigma_x, sigma_z} = 0` and `(p sigma_x + m sigma_z)^2 = (m^2 + p^2) I_2`.
2. **Exact Gaussian-Rational `4x4` 3D Dirac & MIT Bag Audit (Python `0/0/0`):** Verifies the full `4x4` Dirac Clifford algebra over `Q(i)`, dispersion `(alpha.p + m*beta)^2 = (|p|^2 + m^2) I_4`, involution `B_n^2 = I_4`, `{B_n, alpha.n} = 0`, and exact `<psi, (alpha.n) psi> = 0` on 5 rational `S^2` unit normals.
