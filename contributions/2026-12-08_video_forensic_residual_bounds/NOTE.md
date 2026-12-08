# Video Forensic Self-Descriptions: Leveraging Temporally Distributed Forensic Microstructures for Zero-Shot Detection of AI-Generated Videos (`arXiv:2612.11557`)

- **Cycle:** `#2103` | **Contrib:** `#18769` | **Sweep:** `#20555`
- **Opportunity ID:** `OPP-2026-12-08-20585`
- **Domain:** `Video Forensics & Residual Signal Decomposition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_video_forensic_residual_bounds.py`](./verify_video_forensic_residual_bounds.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=0833eabd9b098b63c0501b1ee00073e34725c732c0483c175b83958a00267375`
- **Lean 4.36.0 Module:** [`lean/VideoForensicResidualBounds.lean`](./lean/VideoForensicResidualBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact residual decomposition r_t = eps_t + sigma_t and quadratic energy upper bound ||r_t||^2 <= 2(||eps_t||^2 + ||sigma_t||^2).

- Verified 2 exact-Q multi-frame residual decomposition and quadratic energy envelope checks
- Formalized 20 Init-only Lean 4.36.0 theorems including totalRes_eq_decomp, totalRes_perfect_predictor, and res_energy_le_double (ALL_ZERO_BAD)
