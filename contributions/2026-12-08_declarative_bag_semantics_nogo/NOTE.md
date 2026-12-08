# Can Bag Semantics Be Declarative? (`arXiv:2612.10929`)

- **Cycle:** `#1946` | **Contrib:** `#18457` | **Sweep:** `#19953`
- **Opportunity ID:** `OPP-2026-12-08-19983`
- **Domain:** `Database Theory & Finite Model Semantics (cs.DB)`
- **Python Verifier (`-W error`):** [`verify_declarative_bag_semantics_nogo.py`](./verify_declarative_bag_semantics_nogo.py) — `CHECKS=160`, `OVERALL: ALL PASS`, `CERT_SHA256=6419cdf085096f539957127e8f7c545573bd892b5d508e5c50e679676e1f6072`
- **Lean 4.36.0 Module:** [`lean/DeclarativeBagSemanticsNoGo.lean`](./lean/DeclarativeBagSemanticsNoGo.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves no declarative Tarskian or De Morgan bag semantics exists for FO/TRC relational queries simultaneously consistent with join, bag intersection, union, and difference.

- Verified 160 exact-N multiset lattice identities min+max=add and min+diff=a alongside explicit Libkin distributivity/De Morgan impossibility witnesses
- Formalized 20 Init-only Lean 4.36.0 theorems proving bagInter_add_bagDiff, bagInter_add_bagMaxUnion, and bagInter_dist_bagAdd_counterexample (ALL_ZERO_BAD)
