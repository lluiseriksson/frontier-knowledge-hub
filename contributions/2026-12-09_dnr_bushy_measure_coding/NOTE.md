# Coding Power of Diagonally non Computable Functions (`arXiv:2612.10667`)

- **Cycle:** `#2490` | **Contrib:** `#20995` | **Sweep:** `#23166`
- **Opportunity ID:** `OPP-2026-12-09-22692`
- **Domain:** `Computability Theory, Bushy Tree Measure & DNR Coding (math.LO)`
- **Python Verifier (`-W error`):** [`verify_dnr_bushy_measure_coding.py`](./verify_dnr_bushy_measure_coding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=63d3169153feb0ac7cf43be7a843bbd6c1c65dc70d9227f1e55439ecbec2de30`
- **Lean 4.36.0 Module:** [`lean/DnrBushyMeasureCoding.lean`](./lean/DnrBushyMeasureCoding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bushy-tree measure subtraction B\A is (p-q)-big, Bernoulli DNR hitting avoidance bounds, and logarithmic tree growth N_h(n).

- Verified 3 exact-Q bushy-tree measure subtraction, Bernoulli hitting probability avoidance, and tree budget monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including bushy_diff_add_back, big_sub_two_small, and bushy_tree_strict_step (ALL_ZERO_BAD)
