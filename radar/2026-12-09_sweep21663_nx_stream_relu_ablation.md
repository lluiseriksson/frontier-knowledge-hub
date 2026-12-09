# Sweep #21663 — NXDirection: Bringing the NX-bit to the Residual Stream (`arXiv:2612.11013`, Cycle #2321)

- **Date:** 2026-12-09
- **Paper:** *NXDirection: Bringing the NX-bit to the Residual Stream*, `arXiv:2612.11013` (`LLM Residual Stream Directional Ablation (cs.CR, cs.AI, cs.LG)`)
- **Contribution:** [#19667 — `contributions/2026-12-09_nx_stream_relu_ablation/NOTE.md`](../contributions/2026-12-09_nx_stream_relu_ablation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21693` | **Verifier SHA-256:** `aecb3fc35566efe701bd427aea7d5bec2eef3398ae9dbb56aaabf84697a57eca`
- **Verification:** **CLEAN PASS** — `python -W error verify_nx_stream_relu_ablation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NxStreamReluAblation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q residual ablation vectors confirming exact unit erasure at alpha=1 and half-space preservation
- Formalized 20 Init-only Lean 4.36.0 theorems including dot2_ablate_id, postProj_unit_erasure, and dot2_ortho_exact (ALL_ZERO_BAD)
