# Profinite Groups of Finite Probabilistic Virtual Rank and Automorphism Orbit Thinness (`arXiv:2612.11405`)

- **Cycle:** `#1828` | **Contrib:** `#18339` | **Sweep:** `#19835`
- **Opportunity ID:** `OPP-2026-12-08-19865`
- **Domain:** `Group Theory & Profinite Geometry (math.GR)`
- **Python Verifier (`-W error`):** [`verify_profinite_groups_orbit_thinness.py`](./verify_profinite_groups_orbit_thinness.py) — `CHECKS=66`, `OVERALL: ALL PASS`, `CERT_SHA256=32158e3bbc5a6b65ed544228e47819c12979a8d65777d54b5f92e9fd5e391bed`
- **Lean 4.36.0 Module:** [`lean/ProfiniteGroupsOrbitThinness.lean`](./lean/ProfiniteGroupsOrbitThinness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes k-Aut-orbit thinness of free pro-p groups via complement of Schreier spectrum I_{p,d} = {1 + (d-1) p^m}, lr subadditivity, and (k+1)-orbit lift from finite pvr.

- Verified exact Nielsen-Schreier rank progressions I_{p,d}, divisibility (rank - 1)/(d-1) = p^m, log-rank subadditivity, and finite pvr lift k -> k+1
- Formalized 20 Init-only Lean 4.36.0 theorems for strict Schreier rank growth in m, rank divisibility identities, and lr extension bounds (ALL_ZERO_BAD)
