# Sweep #18752 — RHA Linear Dilution Law, SP Strength/Absorption Recovery & R-CPE Transport (`arXiv:2612.09155`, Cycle #1635)

- **Date:** 2026-12-08
- **Paper:** *Direct utilization of uncontrolled-combustion rice husk ash as a clinker-reducing filler in Portland cement*, `arXiv:2612.09155` (`Low-Carbon Cement Chemistry, Pozzolanic Dilution & Ionic Transport (cond-mat.mtrl-sci)`)
- **Contribution:** [#17485 — `contributions/2026-12-08_rha_clinker_filler_cement/NOTE.md`](../contributions/2026-12-08_rha_clinker_filler_cement/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18782` | **Lemma ID:** `LEM-2026-12-08-333316994`
- **Verification:** **CLEAN PASS** — python -W error verify_rha_clinker_filler_cement.py -> CHECKS=35/35, OVERALL: ALL PASS; lean -DwarningAsError=true RhaClinkerFillerCement.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `2de91f1dc3e9320d64c78b31d40d9d08111dd64ee3b753902b011880a1bacc14`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact XRF convex mass-balance audit (SiO2+Al2O3+Fe2O3 = 80.85% > 70%) and linear dilution baseline verification showing OR25 (35.41 MPa) exceeds dilution (34.83 MPa, eta > 1)
Exact superplasticizer (SP) recovery check proving 3% SP boosts OR30 28d strength (31.80 -> 37.75 MPa, eta > 1.16), cuts w/b (0.50 -> 0.42), and drops water absorption >1/3 (20.36% -> 13.5%)
Constructive Vicat retarding and R-CPE Nyquist limit proofs verifying OR25 wet resistivity stays >48x OPC (1970 vs 40.9 kOhm*cm at 28d) and Rs <= Rs + R1 + R2
