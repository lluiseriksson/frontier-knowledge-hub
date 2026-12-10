# Sweep #29871 — Can Language Models Learn from Failures Alone at Test Time? (`arXiv:2612.15433`, Cycle #3410)

- **Date:** 2026-12-10
- **Paper:** *Can Language Models Learn from Failures Alone at Test Time?*, `arXiv:2612.15433` (`Machine Learning (cs.LG); Computation and Language (cs.CL)`)
- **Contribution:** [#26780 — `contributions/2026-12-10_cored_failure_only_ttt/NOTE.md`](../contributions/2026-12-10_cored_failure_only_ttt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29776` | **Verifier SHA-256:** `6700b8d1af0b7ba6735542f4265a9a8dd396464e5f228cb039d47d244ec2ada3`
- **Verification:** **CLEAN PASS** — `python -W error verify_cored_failure_only_ttt.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoredFailureOnlyTtt.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q test-time-training suites confirming CoRed gamma=1/2 smooth-odds gradient identity, rare-branch hit probability boost, and Pearson chi2 divergence conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including smo_half_grad_identity, smo_boost_above_one, and pass_k_failure_monotone (ALL_ZERO_BAD)
