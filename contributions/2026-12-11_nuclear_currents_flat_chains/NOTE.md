# Nuclear currents: a characterization of flat chains among metric currents via projective tensor products of Lipschitz-free spaces (`arXiv:2612.17258`)

- **Cycle:** `#3518` | **Contrib:** `#27273` | **Sweep:** `#30424`
- **Opportunity ID:** `OPP-2026-12-11-30329`
- **Domain:** `Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_nuclear_currents_flat_chains.py`](./verify_nuclear_currents_flat_chains.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=17c2631213036ea6e3a331f06ee3ea62106cd19c05c52106430e704d1ff02c3c`
- **Lean 4.36.0 Module:** [`NuclearCurrentsFlatChains.lean`](./NuclearCurrentsFlatChains.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies metric vs nuclear current projective-injective tensor norm bound ||T||_eps <= F_nucl(T) (eq:injective-nuclear-norm), Lipschitz pushforward normal/flat exponents max(L^m, L^{m-1}) / max(L^m, L^{m+1}), and counterexample range 2 <= m < d resolving flat-chain equivalence in R^d.

- Verified 3 exact-Q geometric-measure-theory suites confirming projective vs injective tensor bounds, pushforward Lipschitz scaling, and 2 <= m < d regime
- Formalized 20 Init-only Lean 4.36.0 theorems including pushforward_normal_lipschitz_ge_one, abmt_counterexample_dim_range, and calfb_norm_lip_bound_one (ALL_ZERO_BAD)
