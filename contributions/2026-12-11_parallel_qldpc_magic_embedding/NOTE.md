# Parallel embedding for efficient magic in high-rate qLDPC codes (`arXiv:2612.17243`)

- **Cycle:** `#3532` | **Contrib:** `#27647` | **Sweep:** `#30883`
- **Opportunity ID:** `OPP-2026-12-11-30343`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_parallel_qldpc_magic_embedding.py`](./verify_parallel_qldpc_magic_embedding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=31ffb061d839185435f17459cbf0fd72b47814910b860ac7994b355ca0c81145`
- **Lean 4.36.0 Module:** [`ParallelQldpcMagicEmbedding.lean`](./ParallelQldpcMagicEmbedding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parallel magic-code embedding bounds m * n_Q <= n, m <= k & d_esc <= d_Q (eq:embedding_packing_bound), commuting tricycle CSS orthogonality H_X H_Z^T = 0 mod 2 & 9x11 HGP checks, depolarizing normalization (eq:depol), and 8x spacetime / 40x logical error savings.

- Verified 3 exact-Q qLDPC-embedding suites confirming packing & distance bounds, tricycle/HGP CSS parity checks mod 2, and 8x/40x fault-tolerant gains
- Formalized 20 Init-only Lean 4.36.0 theorems including tricycle_css_orthogonality_mod2, embedded_logicals_below_k, and residual_logical_dim_identity (ALL_ZERO_BAD)
