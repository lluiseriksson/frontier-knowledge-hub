# Sweep #6507 — BioEmu2 Scalable Emulation of Biomolecular Dynamics (`arXiv:2611.27924`, Cycle #475)

- **Date:** 2026-12-05
- **Paper:** *BioEmu2: Scalable Emulation of Biomolecular Dynamics*, `arXiv:2611.27924` (`q-bio.BM / cs.LG`)
- **Contribution:** [#6294 — `contributions/2026-12-05_bioemu2_dynamics/NOTE.md`](../contributions/2026-12-05_bioemu2_dynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6532` | **Lemma ID:** `LEM-2026-12-05-333315835`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `ebfdf52e2f837d4ceaeed7b252a724a663c5b97c1313d632f75b331ac753615d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Proved TDS surrogate-potential telescoping cancellation, unbiased tilted importance reweighting, ESS resampling trigger (<7 at Np=14), and positive sigma-reheating variance in exact Q arithmetic.
Verified exact SO(3) chordal identity ||R_C R_N^T - I||_F/sqrt(2) = 2sin(theta/2) across rational Pythagorean quaternions (giving exact c=6/5 for 3-4-5 triangles) and flat-bottom penalty soundness.
Audited PGK MBAR totals (4,032), PUMA 500-rollout yields (391/500 = 78.2%, 3.265 s), FoldBench/Runs N Poses exclusion partitions (32, 39), DNA/RNA steering defect drops, and 20 zero-axiom Lean 4.36.0 theorems.
