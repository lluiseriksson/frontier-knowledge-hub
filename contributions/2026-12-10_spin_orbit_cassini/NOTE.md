# Relativistic Spin--Orbit Dynamics of Highly Oblique Exoplanetary Systems I: Cassini Equilibria and Separatrix-Mediated Transitions (`arXiv:2612.09189`)

- **Cycle:** `#3047` | **Contrib:** `#24562` | **Sweep:** `#27283`
- **Opportunity ID:** `OPP-2026-12-10-27188`
- **Domain:** `Astrophysics & General Relativity (astro-ph.EP; gr-qc)`
- **Python Verifier (`-W error`):** [`verify_spin_orbit_cassini.py`](./verify_spin_orbit_cassini.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d93f07d5f0e4758ae2b17c6a9f0f8a5c8fb227a0df79101696f35ecd6b39b505`
- **Lean 4.36.0 Module:** [`SpinOrbitCassini.lean`](./SpinOrbitCassini.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3D spin precession norm conservation s . (s x l) = 0 eq:spin, cubic smoothstep symmetry h(w) + h(1-w) = 1 and nonnegative derivative 6*w*(1-w) >= 0 eq:ratiohistory, and relativistic GR precession balance eq:alpha / eq:nu.

- Verified 3 exact-Q dynamical suites covering cubic Hermite smoothstep identities, 3D cross-product spin conservation, and relativistic Cassini bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including cross_orthog_left, cross_orthog_right, and lam_path_bounds (ALL_ZERO_BAD)
