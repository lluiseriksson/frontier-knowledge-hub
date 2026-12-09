# NXDirection: Bringing the NX-bit to the Residual Stream (`arXiv:2612.11013`)

- **Cycle:** `#2321` | **Contrib:** `#19667` | **Sweep:** `#21663`
- **Opportunity ID:** `OPP-2026-12-09-21693`
- **Domain:** `LLM Residual Stream Directional Ablation (cs.CR, cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_nx_stream_relu_ablation.py`](./verify_nx_stream_relu_ablation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=aecb3fc35566efe701bd427aea7d5bec2eef3398ae9dbb56aaabf84697a57eca`
- **Lean 4.36.0 Module:** [`lean/NxStreamReluAblation.lean`](./lean/NxStreamReluAblation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ReLU directional ablation identity (h - alpha*[h.d]_+*d).d = h.d - alpha*[h.d]_+*||d||^2 and half-space preservation.

- Verified 3 exact-Q residual ablation vectors confirming exact unit erasure at alpha=1 and half-space preservation
- Formalized 20 Init-only Lean 4.36.0 theorems including dot2_ablate_id, postProj_unit_erasure, and dot2_ortho_exact (ALL_ZERO_BAD)
