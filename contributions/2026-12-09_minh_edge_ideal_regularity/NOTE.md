# A Proof of Minh's Conjecture: The Regularity of Symbolic Powers of Edge Ideals (`arXiv:2612.10727`)

- **Cycle:** `#2456` | **Contrib:** `#20961` | **Sweep:** `#23132`
- **Opportunity ID:** `OPP-2026-12-09-22658`
- **Domain:** `Commutative Algebra & Edge Ideal Symbolic Regularity (math.AC, math.CO)`
- **Python Verifier (`-W error`):** [`verify_minh_edge_ideal_regularity.py`](./verify_minh_edge_ideal_regularity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=40818063a51487d674f2636ab1a0892f570525fe23a670abd1c87edc3ba902e6`
- **Lean 4.36.0 Module:** [`lean/MinhEdgeIdealRegularity.lean`](./lean/MinhEdgeIdealRegularity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies symbolic-integral-ordinary filtration O_s <= B_s <= T_s, defect regularity formulas reg(E_s)=2s-1+d_E, and Minh regularity equality.

- Verified 3 exact defect Hilbert dimension additivity, Minh symbolic-power regularity equality, and Castelnuovo-Mumford shift invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including defect_dim_split, reg_ec_gap_formula, and ses_reg_bound_right (ALL_ZERO_BAD)
