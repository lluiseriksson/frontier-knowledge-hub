# On fixed-point subgroups of automorphisms of ZM-groups (`arXiv:2612.10229`)

- **Cycle:** `#2646` | **Contrib:** `#21881` | **Sweep:** `#24212`
- **Opportunity ID:** `OPP-2026-12-09-24117`
- **Domain:** `Group Theory, Finite Metacyclic ZM-Groups (math.GR)`
- **Python Verifier (`-W error`):** [`verify_zm_group_automorphism_fixed_lattice.py`](./verify_zm_group_automorphism_fixed_lattice.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=28b06a5663cc6a89f1168ce483c4406220a69df3071e6b4cd022e2d367cc2b4f`
- **Lean 4.36.0 Module:** [`lean/ZmGroupAutomorphismFixedLattice.lean`](./lean/ZmGroupAutomorphismFixedLattice.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ZM(m,n,r) fixed-point sublattice criterion d^2 | n (d*e = n/d), bottom generator L = <b^{de}>, and subgroup index divisibility.

- Verified 3 exact-integer ZM(m, n, r) admissible order, e = n / gcd(n, d^2) lattice divisibility, and subgroup lattice strict containment checks
- Formalized 20 Init-only Lean 4.36.0 theorems including lattice_criterion_n_eq_d2q, nondiv_strict_excess, and bottom_index_divides_group (ALL_ZERO_BAD)
