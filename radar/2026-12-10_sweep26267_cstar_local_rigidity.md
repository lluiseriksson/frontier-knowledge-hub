# Sweep #26267 — Local and 2-Local Rigidity on C*-Algebras (`arXiv:2612.09527`, Cycle #2921)

- **Date:** 2026-12-10
- **Paper:** *Local and 2-Local Rigidity on C*-Algebras*, `arXiv:2612.09527` (`Functional Analysis & Operator Algebras (math.FA)`)
- **Contribution:** [#23686 — `contributions/2026-12-10_cstar_local_rigidity/NOTE.md`](../contributions/2026-12-10_cstar_local_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26172` | **Verifier SHA-256:** `8de360c25bbe4deb1dc42fc498268f9df5ecc862420506d3833e7f5a68b8d9e6`
- **Verification:** **CLEAN PASS** — `python -W error verify_cstar_rigidity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CStarLocalRigidity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q matrix-algebra suites over M_3(Q) and M_4(Q) covering trace-skew pairings, isometric lift sections c_E o s_E = id, and Leibniz product rules
- Formalized 20 Init-only Lean 4.36.0 theorems including tr2_mul_comm, tr2_comm_zero, derivation_on_unit_zero, and derivation_neg_law (ALL_ZERO_BAD)
