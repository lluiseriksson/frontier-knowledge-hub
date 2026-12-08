# Sweep #18753 — Evidence-Gated Kill Risk Lattice, Blind vs Informed Audit & Shapley Check Sum (`arXiv:2612.09227`, Cycle #1636)

- **Date:** 2026-12-08
- **Paper:** *FieldMedic: On-Box LLM Doctor for Linux Machines*, `arXiv:2612.09227` (`Autonomous Systems Reliability, Trusted Monitoring & Formal Execution Gates (cs.SE, cs.OS)`)
- **Contribution:** [#17486 — `contributions/2026-12-08_fieldmedic_linux_risk_routing/NOTE.md`](../contributions/2026-12-08_fieldmedic_linux_risk_routing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18783` | **Lemma ID:** `LEM-2026-12-08-333316995`
- **Verification:** **CLEAN PASS** — python -W error verify_fieldmedic_linux_risk_routing.py -> CHECKS=25/25, OVERALL: ALL PASS; lean -DwarningAsError=true FieldmedicLinuxRiskRouting.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a9e93b06f8cee02d9daf208b3ffe837273595c35b5eb34b5642cc16166de0176`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructive Init-only formalization of the 10-rule Evidence AssessRisk lattice proving kill PID is rated low risk (unreviewed) iff positive spinning evidence holds
Exact benchmark dominance across 37 incidents (763 labeled decisions): E-evidence cuts harm >2x on Test (7/28 -> 2/28, passes 16 -> 23/28) and Dev (7/46 -> 3/46, passes 30 -> 34/46)
Exact Shapley check audit summing to 121.9 (~122 prevented harmful low ratings) and blind-review proof eliminating informed sycophancy (MadeHarmful 2 -> 0)
