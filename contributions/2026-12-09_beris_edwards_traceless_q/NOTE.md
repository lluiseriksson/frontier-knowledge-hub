# Global well-posedness and eigenvalue preservation for the initial-boundary value problem of the co-rotational Beris-Edwards system with sixth-order potential in dimension two (`arXiv:2612.10798`)

- **Cycle:** `#2417` | **Contrib:** `#20543` | **Sweep:** `#22649`
- **Opportunity ID:** `OPP-2026-12-09-22239`
- **Domain:** `2D Co-Rotational Beris-Edwards Sixth-Order Q-Tensor PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_beris_edwards_traceless_q.py`](./verify_beris_edwards_traceless_q.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2cc1bfd90f29a5e9324927c1414a95256cb1a468d8c66c4c2160fa0b7aec2205`
- **Lean 4.36.0 Module:** [`lean/BerisEdwardsTracelessQ.lean`](./lean/BerisEdwardsTracelessQ.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies traceless Q-tensor deviator closure tr(Q^2 - tr(Q^2)/3*I) = 0, co-rotational skew orthogonality, and sixth-order coercivity.

- Verified 3 exact-Q traceless Q-tensor deviator closure, co-rotational [W, Q] energy balance, and sixth-order bulk potential coercivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including frobSq2x2_traceless, corot_skew_energy_orthog, and tr_q2_pos_of_nonzero (ALL_ZERO_BAD)
