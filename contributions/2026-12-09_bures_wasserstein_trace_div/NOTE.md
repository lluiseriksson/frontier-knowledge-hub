# Metric characterizations of Transport Trace Divergences (`arXiv:2612.10856`)

- **Cycle:** `#2387` | **Contrib:** `#20123` | **Sweep:** `#22174`
- **Opportunity ID:** `OPP-2026-12-09-22204`
- **Domain:** `Bures-Wasserstein & Transport Trace Divergences (math.FA)`
- **Python Verifier (`-W error`):** [`verify_bures_wasserstein_trace_div.py`](./verify_bures_wasserstein_trace_div.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d35c054bc52d7eae84cba35097b95051b0e05b9bd2d238050c3e895c5eeecb95`
- **Lean 4.36.0 Module:** [`lean/BuresWassersteinTraceDiv.lean`](./lean/BuresWassersteinTraceDiv.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bures-Wasserstein trace divergence BW^2 = Tr(A)+Tr(B)-2F(A,B) = ||X-Y||_F^2 >= 0 and variational fidelity infimum.

- Verified 3 exact-Q Bures-Wasserstein Procrustes factor identity, variational fidelity minimum, and transport divergence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including frobDiffSq_eq_bw_diag, fid_am_gm_diag, and bwSq_anti_fid (ALL_ZERO_BAD)
