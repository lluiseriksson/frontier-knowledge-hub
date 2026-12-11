# Sweep #30424 — Nuclear currents: a characterization of flat chains among metric currents via projective tensor products of Lipschitz-free spaces (`arXiv:2612.17258`, Cycle #3518)

- **Date:** 2026-12-11
- **Paper:** *Nuclear currents: a characterization of flat chains among metric currents via projective tensor products of Lipschitz-free spaces*, `arXiv:2612.17258` (`Functional Analysis (math.FA)`)
- **Contribution:** [#27273 — `contributions/2026-12-11_nuclear_currents_flat_chains/NOTE.md`](../contributions/2026-12-11_nuclear_currents_flat_chains/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30329` | **Verifier SHA-256:** `17c2631213036ea6e3a331f06ee3ea62106cd19c05c52106430e704d1ff02c3c`
- **Verification:** **CLEAN PASS** — `python -W error verify_nuclear_currents_flat_chains.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NuclearCurrentsFlatChains.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q geometric-measure-theory suites confirming projective vs injective tensor bounds, pushforward Lipschitz scaling, and 2 <= m < d regime
- Formalized 20 Init-only Lean 4.36.0 theorems including pushforward_normal_lipschitz_ge_one, abmt_counterexample_dim_range, and calfb_norm_lip_bound_one (ALL_ZERO_BAD)
