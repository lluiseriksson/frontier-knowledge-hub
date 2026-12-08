# Sweep #20537 — The Case for Synthesizing Dataset-Specific Indexes (`arXiv:2612.11649`, Cycle #2085)

- **Date:** 2026-12-08
- **Paper:** *The Case for Synthesizing Dataset-Specific Indexes*, `arXiv:2612.11649` (`Synthesized Learned Indexes & Hoare Contracts (cs.DB)`)
- **Contribution:** [#18751 — `contributions/2026-12-08_learned_index_lower_bound_contract/NOTE.md`](../contributions/2026-12-08_learned_index_lower_bound_contract/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20567` | **Verifier SHA-256:** `aa28816a924d62aeda957752b4642b90580669f6b6493c1902cabe87dcd5bb86`
- **Verification:** **CLEAN PASS** — `python -W error verify_learned_index_lower_bound_contract.py` -> `CHECKS=36`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LearnedIndexLowerBoundContract.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 36 exact integer lower-bound queries across empty, singleton, duplicate, and signed sorted arrays
- Formalized 20 Init-only Lean 4.36.0 theorems including midpointNat_strict_left, lb_left_shrink, and lb_boundary_gap (ALL_ZERO_BAD)
