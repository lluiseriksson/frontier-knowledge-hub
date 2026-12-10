# A Bregman Proximal Point Method with Bound Identification for Linearly Constrained Optimal Transport (`arXiv:2612.15463`)

- **Cycle:** `#3382` | **Contrib:** `#26752` | **Sweep:** `#29843`
- **Opportunity ID:** `OPP-2026-12-10-29748`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_bippa_bregman_transport.py`](./verify_bippa_bregman_transport.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=99df0534e14730cccbc7ac1fe71dbece16ac09bd99ddb73938c57d3b5b4ee36c`
- **Lean 4.36.0 Module:** [`BippaBregmanTransport.lean`](./BippaBregmanTransport.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linearly constrained OT row/col marginal balance & Slater slack s = 1/4 > 0 (eq:lcot, eq:defLq), symmetric Bregman divergence monotonicity identity D(x,y) + D(y,x) = <grad phi(x) - grad phi(y), x - y> > 0, and proximal objective descent.

- Verified 3 exact-Q Bregman OT suites confirming marginal/slack conservation, symmetric Bregman monotonicity, and strict proximal descent
- Formalized 20 Init-only Lean 4.36.0 theorems including proximal_descent_strict_objective, symmetric_bregman_monotone, and slater_slack_strictly_pos (ALL_ZERO_BAD)
