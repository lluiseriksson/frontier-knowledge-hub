# On the Muić Conjecture II: The Structure of the Big Theta Lift (`arXiv:2612.09534`)

- **Cycle:** `#2918` | **Contrib:** `#23683` | **Sweep:** `#26264`
- **Opportunity ID:** `OPP-2026-12-10-26169`
- **Domain:** `Representation Theory & Automorphic Forms (math.RT)`
- **Python Verifier (`-W error`):** [`verify_muic_big_theta.py`](./verify_muic_big_theta.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=845c7d2dec074ca61c5f42ef5b97ebd2486c4a515c8e9768b5c81a540e155129`
- **Lean 4.36.0 Module:** [`MuicBigThetaLifts.lean`](./MuicBigThetaLifts.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Muić Conjecture II tempered L-parameter multiplicity parity rules (even/1 -> length 1, 2l+1 >= 3 -> length 2), Steinberg nu-segment symmetry, and Howe duality (k-2) boundary peeling.

- Verified 3 exact combinatorial suites covering big Theta lift lengths across even/odd Jordan blocks, Steinberg segment endpoints [-(k-1)/2, (k-1)/2], and inductive (k-2) peeling
- Formalized 20 Init-only Lean 4.36.0 theorems including big_theta_len_even, big_theta_len_odd_ge_three, and big_theta_len_bounded (ALL_ZERO_BAD)
