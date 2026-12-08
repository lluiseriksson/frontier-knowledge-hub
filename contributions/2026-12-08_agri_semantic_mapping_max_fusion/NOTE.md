# From Words to Rows: Prompt-Conditioned Real-Time Semantic Mapping for Agricultural Robots (`arXiv:2612.11650`)

- **Cycle:** `#2086` | **Contrib:** `#18752` | **Sweep:** `#20538`
- **Opportunity ID:** `OPP-2026-12-08-20568`
- **Domain:** `Agricultural Semantic Mapping & Pinhole Fusion (cs.RO, cs.CV)`
- **Python Verifier (`-W error`):** [`verify_agri_semantic_mapping_max_fusion.py`](./verify_agri_semantic_mapping_max_fusion.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=7eb314aa6ea17a3fafad69ac98a3e5700b9ab273b9c8dacf4ad7b03adbc317c6`
- **Lean 4.36.0 Module:** [`lean/AgriSemanticMappingMaxFusion.lean`](./lean/AgriSemanticMappingMaxFusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies temporal max-score fusion m_t = max(m_{t-1}, a_t) monotonicity/commutativity, pinhole centering, and depth MAE invariance.

- Verified 8 exact-Q temporal max fusion steps, principal-point reprojection zeros, and MAE calibration distances
- Formalized 20 Init-only Lean 4.36.0 theorems including maxFuse_comm, pinOffset_principal, and absDiff_shift (ALL_ZERO_BAD)
