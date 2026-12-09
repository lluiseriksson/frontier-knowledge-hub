# ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies (`arXiv:2612.10888`)

- **Cycle:** `#2370` | **Contrib:** `#20106` | **Sweep:** `#22157`
- **Opportunity ID:** `OPP-2026-12-09-22187`
- **Domain:** `Flow-Matching Shifted Noise Schedules & Proxy Video Editing (cs.CV, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_proxyeditor_shift_sigma.py`](./verify_proxyeditor_shift_sigma.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e8d4e2df5659a2e221d87a42fb0ef1913698a99f0f727b7ca6ae85d1fb624009`
- **Lean 4.36.0 Module:** [`lean/ProxyEditorShiftSigma.lean`](./lean/ProxyEditorShiftSigma.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shifted flow-matching time schedule sigma(u) = s*u/(denU - u + s*u) in [0, 1], monotonic cross-product invariance, and semigroup composition.

- Verified 3 exact-Q shifted sigma [0, 1] enclosure, inverse duality sigma(1-u, 1/s) = 1 - sigma(u, s), and semigroup checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sigNum_le_den, sig_cross_mono, and sig_semigroup_den (ALL_ZERO_BAD)
