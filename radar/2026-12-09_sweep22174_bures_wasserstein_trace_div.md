# Sweep #22174 — Metric characterizations of Transport Trace Divergences (`arXiv:2612.10856`, Cycle #2387)

- **Date:** 2026-12-09
- **Paper:** *Metric characterizations of Transport Trace Divergences*, `arXiv:2612.10856` (`Bures-Wasserstein & Transport Trace Divergences (math.FA)`)
- **Contribution:** [#20123 — `contributions/2026-12-09_bures_wasserstein_trace_div/NOTE.md`](../contributions/2026-12-09_bures_wasserstein_trace_div/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22204` | **Verifier SHA-256:** `d35c054bc52d7eae84cba35097b95051b0e05b9bd2d238050c3e895c5eeecb95`
- **Verification:** **CLEAN PASS** — `python -W error verify_bures_wasserstein_trace_div.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BuresWassersteinTraceDiv.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bures-Wasserstein Procrustes factor identity, variational fidelity minimum, and transport divergence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including frobDiffSq_eq_bw_diag, fid_am_gm_diag, and bwSq_anti_fid (ALL_ZERO_BAD)
