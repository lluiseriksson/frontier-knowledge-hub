# Beyond Energy Minimization: Harnessing Oscillator Ising Machines for Reusable Solution Portfolios in Frustrated Systems (`arXiv:2612.09632`)

- **Cycle:** `#2876` | **Contrib:** `#23641` | **Sweep:** `#26222`
- **Opportunity ID:** `OPP-2026-12-10-26127`
- **Domain:** `Disordered Systems & Frustrated Optimization, Oscillator Ising Machines (cond-mat.dis-nn)`
- **Python Verifier (`-W error`):** [`verify_oscillator_ising_portfolios.py`](./verify_oscillator_ising_portfolios.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7972c8e40296f9db097fe0947e23a40bd9348ae51e351ff5aaefa2aecdb9c281`
- **Lean 4.36.0 Module:** [`OscillatorIsingPortfolios.lean`](./OscillatorIsingPortfolios.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weighted Ising-disagreement duality E(s) = 2*D(s) - sum |J_ij| exhaustively across 2^4 spin states, exact cluster-flip boundary energy delta, and protected-bond penalty shifts.

- Verified 3 exact-Q suites covering 16-state Ising/disagreement equivalence, Z_2 symmetry, cluster boundary deltas, and protected-bond inversions
- Formalized 20 Init-only Lean 4.36.0 theorems including ising_disagree_edge_duality, cluster_flip_boundary_edge_delta, and protected_bond_flip_shift (ALL_ZERO_BAD)
