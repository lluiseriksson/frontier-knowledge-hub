# Sweep #18735 — Conditional Flow Matching Time-Warped Euler Schedule & TCV Tokamak ELM Rollout Dominance (`arXiv:2612.09728`, Cycle #1618)

- **Date:** 2026-12-08
- **Paper:** *PLASMAFLOW: Data-driven simulation of tokamak plasma diagnostics*, `arXiv:2612.09728` (`Plasma Physics, Generative Flow Matching & Fusion Control Simulation (physics.plasm-ph, cs.LG)`)
- **Contribution:** [#17468 — `contributions/2026-12-08_plasmaflow_tokamak_elm_flow/NOTE.md`](../contributions/2026-12-08_plasmaflow_tokamak_elm_flow/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18765` | **Lemma ID:** `LEM-2026-12-08-333316977`
- **Verification:** **CLEAN PASS** — python -W error verify_plasmaflow_tokamak_elm_flow.py -> CHECKS=433/433, OVERALL: ALL PASS; lean -DwarningAsError=true PlasmaflowTokamakElmFlow.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `6acadf60f557c4d3ef4a76201cadd51e995f699a3f2c3667d3c62712e2dd9d4d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive 433-check exact Q proof of Conditional Flow Matching constant velocity slope (x^{t2} - x^{t1})/(t2 - t1) = x^1 - x^0 and exact N=120 quadratic time-warped Euler schedule tau_i = 1 - (1 - i/N)^2
Exact discrete telescoping and second-difference verification showing warped steps delta_i = (2(N-i)-1)/N^2 strictly shrink by 2/N^2 while exactly summing to unity and recovering x^1
Exact Table 1 TCV tokamak rollout dominance check across all 43 test shots: PlasmaFlow's LATE half (windows 6-11) beats EVERY baseline's EARLY half on all peak OT and peak-count metrics, cutting U-Net |dN| by 2-9x
