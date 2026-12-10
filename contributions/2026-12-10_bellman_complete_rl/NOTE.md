# Computationally Efficient Reinforcement Learning under Linear Bellman Completeness (`arXiv:2612.08768`)

- **Cycle:** `#3209` | **Contrib:** `#25464` | **Sweep:** `#28335`
- **Opportunity ID:** `OPP-2026-12-10-28240`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_bellman_complete_rl.py`](./verify_bellman_complete_rl.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bb7e3103666d3c6d42986fa3c35f1764e87e9463bce185fcd56de4d208ee9666`
- **Lean 4.36.0 Module:** [`BellmanCompleteRl.lean`](./BellmanCompleteRl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies directional support-function width bound W_M(s) <= 2d/sqrt(lambda) eq:width/eq:widthprops, shared-direction optimistic bridge inequality h_K(w^*) - <w,a> <= <w^*-w, z^o> + g_K lem:bridge, and Bellman-linear regression conservation eq:lbc.

- Verified 3 exact-Q RL suites confirming W_M(s) = 2 <= 2d/sqrt(lambda), bridge sandwich 1/4 <= 3/4, and exact Bellman linear expectation 5/2
- Formalized 20 Init-only Lean 4.36.0 theorems including bridge_inequality_slack, gap_family_min_two, and vector_difference_anti (ALL_ZERO_BAD)
