# VLX-Decide: Towards Reasoning-Driven Decision-Making for VLM-Based Cross-Modal Diagnostic Agents (`arXiv:2612.11416`)

- **Cycle:** `#2146` | **Contrib:** `#18812` | **Sweep:** `#20598`
- **Opportunity ID:** `OPP-2026-12-08-20628`
- **Domain:** `Multi-Agent Diagnostic Reasoning & Weighted Evidence Scoring (cs.CL, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_vlx_decide_madi_weighted_score.py`](./verify_vlx_decide_madi_weighted_score.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=0e47e4614081de0bcea11610b201f9d71500ea1d9a50a1bd28b23fe47bd407bd`
- **Lean 4.36.0 Module:** [`lean/VlxDecideMadiWeightedScore.lean`](./lean/VlxDecideMadiWeightedScore.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted cross-modal MADI diagnostic scores, monotone [0,1] clamping idempotence, and zero-clamped threshold gating.

- Verified 6 exact-Q MADI evidence aggregations over unit-bounded clamped confidence scores and cutoff regimes
- Formalized 20 Init-only Lean 4.36.0 theorems including clampUnit_mono, clampUnit_idem, and chanceNum_clamped_zero (ALL_ZERO_BAD)
