# WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling (`arXiv:2612.11702`)

- **Cycle:** `#2021` | **Contrib:** `#18532` | **Sweep:** `#20028`
- **Opportunity ID:** `OPP-2026-12-08-20058`
- **Domain:** `3D World Modeling & Geometric Consistency (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_worldrender_proxy_world_modeling.py`](./verify_worldrender_proxy_world_modeling.py) — `CHECKS=73`, `OVERALL: ALL PASS`, `CERT_SHA256=8c005cc7c9a3eb9045ef97d4db7b29269849aaf3a20847ce31307be031fbf8df`
- **Lean 4.36.0 Module:** [`lean/WorldrenderProxyWorldModeling.lean`](./lean/WorldrenderProxyWorldModeling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies revisit memory support exclusion S = (F(t_H) cap F(t_R)) \ U_{t in J} F(t), linear depth-visibility tolerance |z-d| <= 0.15 + 0.03 d, and DINO cosine similarity.

- Verified 73 exact rational temporal visibility bands, set-exclusion support partitions, and S^2 DINO feature alignment scores
- Formalized 20 Init-only Lean 4.36.0 theorems including visBandScaled_monotone, gapInterval_nonneg, and unit_cos_lower_margin (ALL_ZERO_BAD)
