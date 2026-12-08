# Sweep #18746 — Tool-Vision Conflict Resolution, Perturbation Resilience & 2DGS Closed-Loop Rollout Audit (`arXiv:2612.09755`, Cycle #1629)

- **Date:** 2026-12-08
- **Paper:** *CityLoop: Sandbox for Tool-Grounded Urban Navigation*, `arXiv:2612.09755` (`Urban Embodied Navigation, Tool-Grounded VLMs & Closed-Loop 2DGS Evaluation (cs.RO, cs.CL)`)
- **Contribution:** [#17479 — `contributions/2026-12-08_cityloop_urban_navigation/NOTE.md`](../contributions/2026-12-08_cityloop_urban_navigation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18776` | **Lemma ID:** `LEM-2026-12-08-333316988`
- **Verification:** **CLEAN PASS** — python -W error verify_cityloop_urban_navigation.py -> CHECKS=95/95, OVERALL: ALL PASS; lean -DwarningAsError=true CityloopUrbanNavigation.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `820ea7188c5f29fedfd2b135daab21b690eccc382511f147bed9918b2caf6efb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive 95-check Table 1 audit across 11 systems confirming RouteGround leads all 4 Keypoint Decision columns (78.4% clean vs 47.6% GPT-5.6-sol; 59.0% Med vs 26.0%) and all 4 2DGS closed-loop columns
Constructive isolation of the POI-to-Execution decoupling gap: proprietary VLMs exceed 93% POI accuracy yet collapse to <=2% clean closed-loop arrival and 0% under any perturbation
Exact perturbation resilience & physical zero-shot transfer audit (46% -> 32% closed-loop under Med localization error; 6/20 = 30% physical real-world trials)
