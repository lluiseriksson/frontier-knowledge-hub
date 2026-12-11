# Sweep #30377 — On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models (`arXiv:2612.17319`, Cycle #3471)

- **Date:** 2026-12-11
- **Paper:** *On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models*, `arXiv:2612.17319` (`Machine Learning (cs.LG); Artificial Intelligence (cs.AI); Computation and Language (cs.CL)`)
- **Contribution:** [#27226 — `contributions/2026-12-11_opsd_thinking_collapse/NOTE.md`](../contributions/2026-12-11_opsd_thinking_collapse/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30282` | **Verifier SHA-256:** `813f6518d4032d9bb3b8c44f191990df7bd0ebf5a3f847847dedbced97a20f25`
- **Verification:** **CLEAN PASS** — `python -W error verify_opsd_thinking_collapse.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OpsdThinkingCollapse.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q reasoning-collapse suites confirming IBFS normalized info density, PVI reasoning-step telescoping, and OPSD log-probability advantage alignment
- Formalized 20 Init-only Lean 4.36.0 theorems including ibfs_numerator_bounded, pvi_reasoning_telescoping, and entropy_reduction_monotone (ALL_ZERO_BAD)
