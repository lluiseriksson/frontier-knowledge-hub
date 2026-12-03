# Sweep #519 — Bloch-Sphere Curvature of Quantum Evolutions: Constructive Lean 4 Denominator-Free Eq. (q13) Curvature Pythagoras & Constant-Hamiltonian Precession Laws (`arXiv:2612.02104`)

- **Date (UTC):** 2026-12-03T01:47:26Z
- **Original author(s):** Carlo Cafaro & James Schneeloch ([arXiv:2612.02104](https://arxiv.org/abs/2612.02104))
- **Contribution:** `contributions/2026-12-03_bloch-sphere-quantum-curvature-pythagoras-and-precession-lean` (#503)
- **Verification:** Python `0/0/0` (`5364fc2fe104d6ea`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Denominator-Free Bloch-Sphere Curvature Pythagoras & Precession (Lean 4 `3/3`, `0 Classical.choice`):** proves Lagrange/Darboux orthogonality, `||r||²||v×a||² = (a·(r×v))² + ||v||⁶` (`Eq. (q13)`), and `||v×a||² = ||ω||²||v||⁴` for constant-Hamiltonian precession.
  - **260-Case Exact Rational Curvature Audit (`0/0/0`):** verifies `180` general `κ² = κ_g² + 1` states and `80` precession trajectories with zero floats.
