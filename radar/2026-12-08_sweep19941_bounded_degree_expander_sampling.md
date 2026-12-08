# Sweep #19941 — Extracting Bounded-Degree Expanders from Dense Irregular Hosts with Near-Uniform Sampling (`arXiv:2612.10999`, Cycle #1934)

- **Date:** 2026-12-08
- **Paper:** *Extracting Bounded-Degree Expanders from Dense Irregular Hosts with Near-Uniform Sampling*, `arXiv:2612.10999` (`Distributed Graph Algorithms & Expander Sampling (cs.DC)`)
- **Contribution:** [#18445 — `contributions/2026-12-08_bounded_degree_expander_sampling/NOTE.md`](../contributions/2026-12-08_bounded_degree_expander_sampling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19971` | **Verifier SHA-256:** `4faf51aed1d2c809b51ca7d2db9bf97d287494e79b9be9a67553723c852cca19`
- **Verification:** **CLEAN PASS** — `python -W error verify_bounded_degree_expander_sampling.py` -> `CHECKS=70`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BoundedDegreeExpanderSampling.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 70 exact-Q Maclaurin symmetric-mean chains E_k^(k-1) <= E_{k-1}^k and exact Cheeger conductance cuts across all subsets of K_{3,3}
- Formalized 20 Init-only Lean 4.36.0 theorems for maclaurin_two_terms, maclaurin_two_le_sum_sq, and mcdiarmidDenom_pos (ALL_ZERO_BAD)
