# Sweep #23132 — A Proof of Minh's Conjecture: The Regularity of Symbolic Powers of Edge Ideals (`arXiv:2612.10727`, Cycle #2456)

- **Date:** 2026-12-09
- **Paper:** *A Proof of Minh's Conjecture: The Regularity of Symbolic Powers of Edge Ideals*, `arXiv:2612.10727` (`Commutative Algebra & Edge Ideal Symbolic Regularity (math.AC, math.CO)`)
- **Contribution:** [#20961 — `contributions/2026-12-09_minh_edge_ideal_regularity/NOTE.md`](../contributions/2026-12-09_minh_edge_ideal_regularity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22658` | **Verifier SHA-256:** `40818063a51487d674f2636ab1a0892f570525fe23a670abd1c87edc3ba902e6`
- **Verification:** **CLEAN PASS** — `python -W error verify_minh_edge_ideal_regularity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinhEdgeIdealRegularity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact defect Hilbert dimension additivity, Minh symbolic-power regularity equality, and Castelnuovo-Mumford shift invariance checks
- Formalized 20 Init-only Lean 4.36.0 theorems including defect_dim_split, reg_ec_gap_formula, and ses_reg_bound_right (ALL_ZERO_BAD)
