# Sweep #5182 — Optimal Sobolev Trace Thresholds on Manifolds with Boundary (`arXiv:2612.04999`, Cycle #371)

- **Date:** 2026-12-04
- **Paper:** *Optimal Sobolev trace inequalities on manifolds with boundary*, `arXiv:2612.04999` (`math.FA / math.AP / math.DG`)
- **Contribution:** [#5036 — `contributions/2026-12-04_sobolev_trace_thresholds/NOTE.md`](../contributions/2026-12-04_sobolev_trace_thresholds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5207` | **Lemma ID:** `LEM-2026-12-04-333315731`
- **Verification:** **CLEAN PASS** — python -W error verify_sobolev_trace_thresholds.py (OVERALL: ALL PASS, ZERO floats; 511 conversion + 350 deficit + 120 cutcounter + 53 continuity + 22 gap checks) + Lean 4.36.0 (20/20 theorems, 0 sorry, 0 warnings, 0 Classical.choice). (SHA-256 `ee488c5bb6673f7ebbe7d0eebde0d6d629e93535e957cb870ad8c7a0d42134fa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
511 conversion-grid & 53 transition-continuity checks verify the 4-regime threshold Theta(n,p) (n>=3) and 3-regime planar Theta(2,p) in exact rational/quadratic-surd arithmetic.
350 deficit-coefficient & 120 truncated-bubble checks verify the Case-1 deficit numerator (p-1)(n-p)/(n+1-2p) and Regime-3 cutoff bound p/(p-1) < theta_opt < p/alpha < p (20 Lean 4.36.0 theorems).
