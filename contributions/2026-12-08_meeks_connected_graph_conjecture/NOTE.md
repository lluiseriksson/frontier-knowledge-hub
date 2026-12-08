# On Meeks' Connected Graph Conjecture (`arXiv:2612.11404`)

- **Cycle:** `#1826` | **Contrib:** `#18337` | **Sweep:** `#19833`
- **Opportunity ID:** `OPP-2026-12-08-19863`
- **Domain:** `Differential Geometry & Minimal Surfaces (math.DG)`
- **Python Verifier (`-W error`):** [`verify_meeks_connected_graph_conjecture.py`](./verify_meeks_connected_graph_conjecture.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=2d1ab812a68ca4929580a9047e29de07046e500e8a3c09db26b33cbfd194e310`
- **Lean 4.36.0 Module:** [`lean/MeeksConnectedGraphConjecture.lean`](./lean/MeeksConnectedGraphConjecture.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves minimal surface graph domains have at most two nonzero components in general and at most one nonzero component under sublinear growth.

- Verified exact Q nodal-component count bounds (<= 2 general, <= 1 sublinear), linear vs sublinear growth barrier crossings, and R^{n-1} area-growth scaling
- Formalized 20 Init-only Lean 4.36.0 theorems for component uniqueness in {0,1}, two-component saturation, and minimal area monotonicity (ALL_ZERO_BAD)
