# Sweep #24212 — On fixed-point subgroups of automorphisms of ZM-groups (`arXiv:2612.10229`, Cycle #2646)

- **Date:** 2026-12-09
- **Paper:** *On fixed-point subgroups of automorphisms of ZM-groups*, `arXiv:2612.10229` (`Group Theory, Finite Metacyclic ZM-Groups (math.GR)`)
- **Contribution:** [#21881 — `contributions/2026-12-09_zm_group_automorphism_fixed_lattice/NOTE.md`](../contributions/2026-12-09_zm_group_automorphism_fixed_lattice/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24117` | **Verifier SHA-256:** `28b06a5663cc6a89f1168ce483c4406220a69df3071e6b4cd022e2d367cc2b4f`
- **Verification:** **CLEAN PASS** — `python -W error verify_zm_group_automorphism_fixed_lattice.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ZmGroupAutomorphismFixedLattice.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer ZM(m, n, r) admissible order, e = n / gcd(n, d^2) lattice divisibility, and subgroup lattice strict containment checks
- Formalized 20 Init-only Lean 4.36.0 theorems including lattice_criterion_n_eq_d2q, nondiv_strict_excess, and bottom_index_divides_group (ALL_ZERO_BAD)
