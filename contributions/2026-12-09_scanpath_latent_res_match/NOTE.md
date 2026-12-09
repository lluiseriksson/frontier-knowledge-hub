# Learning to Match Latent Features for Object-Level Scanpath Prediction (`arXiv:2612.11060`)

- **Cycle:** `#2303` | **Contrib:** `#19649` | **Sweep:** `#21645`
- **Opportunity ID:** `OPP-2026-12-09-21675`
- **Domain:** `Object-Level Scanpath Prediction & Latent Matching (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_scanpath_latent_res_match.py`](./verify_scanpath_latent_res_match.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b647c071912157916876f39bc335db07b340423b1ad8fbf7abb2629c7a8c5548`
- **Lean 4.36.0 Module:** [`lean/ScanpathLatentResMatch.lean`](./lean/ScanpathLatentResMatch.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies latent residual matching step f_hat = f_tilde + gamma*(f_tilde - f) with exact contraction factor (1 + gamma) and gamma = -1 zero-error cancellation.

- Verified 3 exact-Q latent feature residual matching steps confirming strict error contraction for -2 < gamma < 0
- Formalized 20 Init-only Lean 4.36.0 theorems including latentPostErr_factored, latentMatch_exact_neg_one, and latentPostErr_sq (ALL_ZERO_BAD)
