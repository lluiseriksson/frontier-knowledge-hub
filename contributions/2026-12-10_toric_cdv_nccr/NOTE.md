# Non-Commutative Crepant Resolutions of Toric Compound Du Val Singularities (`arXiv:2612.08947`)

- **Cycle:** `#3138` | **Contrib:** `#25028` | **Sweep:** `#27819`
- **Opportunity ID:** `OPP-2026-12-10-27724`
- **Domain:** `Algebraic Geometry / Commutative Algebra / Rep Theory (math.AG; math.AC; math.RT)`
- **Python Verifier (`-W error`):** [`verify_toric_cdv_nccr.py`](./verify_toric_cdv_nccr.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=22b2460c3a88d683e33948395d85172de76949e3beb6286822b96802d1e49583`
- **Lean 4.36.0 Module:** [`ToricCdvNccr.lean`](./ToricCdvNccr.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cyclic annulus sign-transition conservation |S+| = |S-| and |S-| + |H+| = n - q eq_polygon_label/degree_func_cDV, class group kernel Z^2/<(p,q)> eq_Cl_description, and GL tilting summands.

- Verified 3 exact toric-quiver combinatorial suites confirming permutation-invariant transition counts S+/S-/H+/H-, saturated divisor class kernel, and p*q tilting lattice blocks
- Formalized 20 Init-only Lean 4.36.0 theorems including class_group_relation_kernel, cyclic_transition_balance, and initial_sequence_signed_sum (ALL_ZERO_BAD)
