# Physics First, Aesthetics Later: Efficient Inference-Time Reward Alignment for Video Generation (`arXiv:2612.11706`)

- **Cycle:** `#2025` | **Contrib:** `#18536` | **Sweep:** `#20032`
- **Opportunity ID:** `OPP-2026-12-08-20062`
- **Domain:** `Video Generation Reward Alignment & Graph Smoothing (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_pala_denoising_compute_allocation.py`](./verify_pala_denoising_compute_allocation.py) — `CHECKS=13`, `OVERALL: ALL PASS`, `CERT_SHA256=78f1026ac02f7988693595c89ec3519ddf1193eef6437fe272a1080121d6bb67`
- **Lean 4.36.0 Module:** [`lean/PalaDenoisingComputeAllocation.lean`](./lean/PalaDenoisingComputeAllocation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies temporal Laplacian Tikhonov smoothing (I + mu L) v = g normal optimality, Kendall rank stability kappa in [-1, 1], and cosine surprise bounds S(x) in [0, 2].

- Verified 13 exact-Q graph-Laplacian linear solves, Tikhonov quadratic optimality, mean conservation, Kendall tau symmetry, and cosine surprise intervals
- Formalized 20 Init-only Lean 4.36.0 theorems including lapDiag_strict_pos, surpriseGap_upper, and temporal_diff_cancel (ALL_ZERO_BAD)
